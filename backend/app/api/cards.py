"""
Credit Cards API endpoints.
Handles card CRUD operations and admin features.
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from ..core.database import get_db
from ..models.card import CreditCard
from ..models.user import User
from ..schemas.card import CreditCardCreate, CreditCardUpdate, CreditCardResponse
from ..api.auth import get_current_user

router = APIRouter(prefix="/cards", tags=["Credit Cards"])


@router.get("", response_model=List[CreditCardResponse])
def get_all_cards(
    skip: int = 0,
    limit: int = 100,
    bank: Optional[str] = Query(None, description="Filter by bank name"),
    min_reward_rate: Optional[float] = Query(None, description="Minimum average reward rate"),
    max_annual_fee: Optional[float] = Query(None, description="Maximum annual fee"),
    db: Session = Depends(get_db)
):
    """
    Get all available credit cards.

    Optional filters:
    - **bank**: Filter by bank name (partial match)
    - **min_reward_rate**: Minimum average reward rate
    - **max_annual_fee**: Maximum annual fee
    """
    query = db.query(CreditCard).filter(CreditCard.is_active == True)

    # Apply filters
    if bank:
        query = query.filter(CreditCard.bank.ilike(f"%{bank}%"))

    if min_reward_rate is not None:
        # Filter by average reward rate
        query = query.filter(
            (CreditCard.food_reward_rate + CreditCard.travel_reward_rate + CreditCard.shopping_reward_rate) / 3 >= min_reward_rate
        )

    if max_annual_fee is not None:
        query = query.filter(CreditCard.annual_fee <= max_annual_fee)

    cards = query.offset(skip).limit(limit).all()
    return cards


@router.get("/{card_id}", response_model=CreditCardResponse)
def get_card(card_id: int, db: Session = Depends(get_db)):
    """
    Get details of a specific credit card.
    """
    card = db.query(CreditCard).filter(CreditCard.id == card_id).first()

    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Credit card not found"
        )

    return card


@router.post("", response_model=CreditCardResponse, status_code=status.HTTP_201_CREATED)
def create_card(
    card_data: CreditCardCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create a new credit card (Admin only).

    Requires authentication and admin privileges.
    """
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required"
        )

    new_card = CreditCard(**card_data.model_dump())
    db.add(new_card)
    db.commit()
    db.refresh(new_card)

    return new_card


@router.put("/{card_id}", response_model=CreditCardResponse)
def update_card(
    card_id: int,
    card_data: CreditCardUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Update a credit card (Admin only).

    Requires authentication and admin privileges.
    """
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required"
        )

    card = db.query(CreditCard).filter(CreditCard.id == card_id).first()
    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Credit card not found"
        )

    # Update only provided fields
    update_data = card_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(card, field, value)

    db.commit()
    db.refresh(card)

    return card


@router.delete("/{card_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_card(
    card_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Delete a credit card (Admin only).

    Soft deletes by setting is_active = False.
    Requires authentication and admin privileges.
    """
    if not current_user.is_admin:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin privileges required"
        )

    card = db.query(CreditCard).filter(CreditCard.id == card_id).first()
    if not card:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Credit card not found"
        )

    # Soft delete
    card.is_active = False
    db.commit()

    return None


@router.get("/stats/summary")
def get_card_statistics(db: Session = Depends(get_db)):
    """
    Get summary statistics of all credit cards.

    Returns count by bank, average reward rates, fee ranges, etc.
    """
    cards = db.query(CreditCard).filter(CreditCard.is_active == True).all()

    if not cards:
        return {"message": "No cards available"}

    # Bank distribution
    bank_counts = {}
    for card in cards:
        bank_counts[card.bank] = bank_counts.get(card.bank, 0) + 1

    # Average reward rates
    avg_food = sum(c.food_reward_rate for c in cards) / len(cards)
    avg_travel = sum(c.travel_reward_rate for c in cards) / len(cards)
    avg_shopping = sum(c.shopping_reward_rate for c in cards) / len(cards)

    # Fee statistics
    fees = [c.annual_fee for c in cards]
    joining_fees = [c.joining_fee for c in cards]

    return {
        "total_cards": len(cards),
        "banks": bank_counts,
        "average_reward_rates": {
            "food": round(avg_food, 2),
            "travel": round(avg_travel, 2),
            "shopping": round(avg_shopping, 2)
        },
        "annual_fee_range": {
            "min": min(fees),
            "max": max(fees),
            "average": round(sum(fees) / len(fees), 2)
        },
        "joining_fee_range": {
            "min": min(joining_fees),
            "max": max(joining_fees),
            "average": round(sum(joining_fees) / len(joining_fees), 2)
        }
    }
