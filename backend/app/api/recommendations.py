"""
Recommendation API endpoints.
Core functionality for credit card recommendations.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ..core.database import get_db
from ..models.card import CreditCard
from ..models.user import User
from ..models.recommendation import UserRecommendation
from ..schemas.recommendation import (
    SpendingInput,
    RecommendationResponse,
    ComboRecommendationResponse,
)
from ..schemas.card import CreditCardResponse
from ..utils.recommendation_engine import (
    get_single_recommendation,
    get_combo_recommendation,
    get_cards_by_filter,
)
from ..api.auth import get_current_user

router = APIRouter(prefix="/recommend", tags=["Recommendations"])


@router.post("", response_model=RecommendationResponse)
def get_best_card(
    spending: SpendingInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get the best single credit card recommendation based on spending.

    Analyzes all available cards and returns the one that maximizes
    reward points for your spending pattern.

    - **monthly_food**: Monthly spending on food/dining
    - **monthly_travel**: Monthly spending on travel
    - **monthly_shopping**: Monthly shopping spending
    - **monthly_other**: Other monthly spending (optional)
    """
    # Get all active cards
    cards = db.query(CreditCard).filter(CreditCard.is_active == True).all()

    if not cards:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No credit cards available for recommendation"
        )

    # Get recommendation
    recommendation = get_single_recommendation(
        cards=cards,
        monthly_food=spending.monthly_food,
        monthly_travel=spending.monthly_travel,
        monthly_shopping=spending.monthly_shopping,
        monthly_other=spending.monthly_other
    )

    # Save recommendation history (optional)
    try:
        history = UserRecommendation(
            user_id=current_user.id,
            monthly_food=spending.monthly_food,
            monthly_travel=spending.monthly_travel,
            monthly_shopping=spending.monthly_shopping,
            recommended_card_id=recommendation.recommended_card.card_id,
            recommended_points=recommendation.recommended_card.total_annual_points,
            recommendation_type="single"
        )
        db.add(history)
        db.commit()
    except Exception:
        db.rollback()
        # Don't fail the request if history save fails

    return recommendation


@router.post("/combo", response_model=ComboRecommendationResponse)
def get_best_combo(
    spending: SpendingInput,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get the best combination of credit cards.

    Uses optimization to find the best 2-card (or more) combination
    by assigning different spending categories to different cards.

    This maximizes rewards by using each card for its strongest category.

    - **monthly_food**: Monthly spending on food/dining
    - **monthly_travel**: Monthly spending on travel
    - **monthly_shopping**: Monthly shopping spending
    - **monthly_other**: Other monthly spending (optional)
    """
    # Get all active cards
    cards = db.query(CreditCard).filter(CreditCard.is_active == True).all()

    if not cards:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="No credit cards available for recommendation"
        )

    # Get combo recommendation
    recommendation = get_combo_recommendation(
        cards=cards,
        monthly_food=spending.monthly_food,
        monthly_travel=spending.monthly_travel,
        monthly_shopping=spending.monthly_shopping,
        monthly_other=spending.monthly_other,
        max_cards=2  # Maximum 2 cards in combination
    )

    # Save recommendation history
    try:
        if recommendation.card_combination:
            history = UserRecommendation(
                user_id=current_user.id,
                monthly_food=spending.monthly_food,
                monthly_travel=spending.monthly_travel,
                monthly_shopping=spending.monthly_shopping,
                recommended_card_id=recommendation.card_combination[0].card_id,
                recommended_points=recommendation.total_annual_points,
                recommendation_type="combo"
            )
            db.add(history)
            db.commit()
    except Exception:
        db.rollback()

    return recommendation


@router.post("/compare", response_model=dict)
def compare_cards(
    spending: SpendingInput,
    card_ids: List[int],
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Compare specific cards side by side.

    Provide a list of card IDs to compare their rewards for your spending.
    """
    from ..utils.recommendation_engine import calculate_card_points

    cards = db.query(CreditCard).filter(
        CreditCard.id.in_(card_ids),
        CreditCard.is_active == True
    ).all()

    if len(cards) != len(card_ids):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="One or more cards not found"
        )

    comparisons = []
    for card in cards:
        points = calculate_card_points(
            card=card,
            monthly_food=spending.monthly_food,
            monthly_travel=spending.monthly_travel,
            monthly_shopping=spending.monthly_shopping,
            monthly_other=spending.monthly_other
        )
        comparisons.append(points)

    # Sort by net value
    comparisons.sort(key=lambda x: x.net_value, reverse=True)

    return {
        "comparisons": comparisons,
        "best_card": comparisons[0] if comparisons else None,
        "total_annual_spending": (
            spending.monthly_food +
            spending.monthly_travel +
            spending.monthly_shopping +
            spending.monthly_other
        ) * 12
    }


@router.get("/cards/list", response_model=List[CreditCardResponse])
def get_cards_for_recommendation(
    db: Session = Depends(get_db)
):
    """
    Get all active cards for recommendation display.

    Public endpoint (no auth required) to fetch card list.
    """
    cards = db.query(CreditCard).filter(CreditCard.is_active == True).all()
    return cards
