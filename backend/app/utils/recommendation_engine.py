"""
Credit Card Recommendation Engine.

Uses optimization algorithms to find the best card or combination of cards
based on user spending patterns.
"""
from typing import List, Dict, Tuple, Optional
from itertools import combinations
import numpy as np

from ..models.card import CreditCard
from ..schemas.recommendation import (
    CardPoints,
    ComboCardPoints,
    RecommendationResponse,
    ComboRecommendationResponse,
)


def calculate_card_points(
    card: CreditCard,
    monthly_food: float,
    monthly_travel: float,
    monthly_shopping: float,
    monthly_other: float = 0
) -> CardPoints:
    """
    Calculate annual points for a card based on spending.

    Args:
        card: The credit card to calculate points for
        monthly_food: Monthly food spending
        monthly_travel: Monthly travel spending
        monthly_shopping: Monthly shopping spending
        monthly_other: Monthly other spending

    Returns:
        CardPoints object with detailed breakdown
    """
    # Calculate monthly points per category
    monthly_food_points = monthly_food * card.food_reward_rate
    monthly_travel_points = monthly_travel * card.travel_reward_rate
    monthly_shopping_points = monthly_shopping * card.shopping_reward_rate
    monthly_other_points = monthly_other * card.other_reward_rate

    # Total monthly points (apply cap if exists)
    total_monthly = (
        monthly_food_points +
        monthly_travel_points +
        monthly_shopping_points +
        monthly_other_points
    )

    if card.monthly_cap > 0:
        # Proportionally cap each category
        if total_monthly > card.monthly_cap:
            ratio = card.monthly_cap / total_monthly
            monthly_food_points *= ratio
            monthly_travel_points *= ratio
            monthly_shopping_points *= ratio
            monthly_other_points *= ratio

    # Annual points
    annual_food = monthly_food_points * 12
    annual_travel = monthly_travel_points * 12
    annual_shopping = monthly_shopping_points * 12
    annual_other = monthly_other_points * 12

    total_annual = annual_food + annual_travel + annual_shopping + annual_other
    total_annual += card.welcome_bonus  # One-time bonus

    # Net value (points - fees, assuming 1 point = 1 rupee value)
    net_value = total_annual - card.annual_fee

    return CardPoints(
        card_id=card.id,
        card_name=card.name,
        bank=card.bank,
        food_points=round(annual_food, 2),
        travel_points=round(annual_travel, 2),
        shopping_points=round(annual_shopping, 2),
        other_points=round(annual_other, 2),
        total_annual_points=round(total_annual, 2),
        annual_fee=card.annual_fee,
        welcome_bonus=card.welcome_bonus,
        net_value=round(net_value, 2)
    )


def get_single_recommendation(
    cards: List[CreditCard],
    monthly_food: float,
    monthly_travel: float,
    monthly_shopping: float,
    monthly_other: float = 0
) -> RecommendationResponse:
    """
    Find the best single card recommendation.

    Args:
        cards: List of available credit cards
        monthly_food: Monthly food spending
        monthly_travel: Monthly travel spending
        monthly_shopping: Monthly shopping spending
        monthly_other: Monthly other spending

    Returns:
        RecommendationResponse with best card and full ranking
    """
    # Calculate points for all cards
    card_points_list = [
        calculate_card_points(card, monthly_food, monthly_travel, monthly_shopping, monthly_other)
        for card in cards
    ]

    # Sort by net value (descending)
    card_points_list.sort(key=lambda x: x.net_value, reverse=True)

    total_spending = (monthly_food + monthly_travel + monthly_shopping + monthly_other) * 12

    return RecommendationResponse(
        recommended_card=card_points_list[0],
        all_cards_ranking=card_points_list,
        total_annual_spending=round(total_spending, 2),
        recommendation_type="single"
    )


def get_combo_recommendation(
    cards: List[CreditCard],
    monthly_food: float,
    monthly_travel: float,
    monthly_shopping: float,
    monthly_other: float = 0,
    max_cards: int = 2
) -> ComboRecommendationResponse:
    """
    Find the best combination of cards using optimization.

    Strategy: Try all possible card combinations and category assignments
    to find the maximum net value.

    Args:
        cards: List of available credit cards
        monthly_food: Monthly food spending
        monthly_travel: Monthly travel spending
        monthly_shopping: Monthly shopping spending
        monthly_other: Monthly other spending
        max_cards: Maximum number of cards to combine

    Returns:
        ComboRecommendationResponse with optimal card combination
    """
    categories = {
        "food": monthly_food,
        "travel": monthly_travel,
        "shopping": monthly_shopping,
        "other": monthly_other
    }

    # Filter active cards
    active_cards = [c for c in cards if c.is_active]

    best_combo = None
    best_net_value = float('-inf')
    best_total_points = 0
    best_total_fees = 0

    # Try combinations of 1 to max_cards
    for num_cards in range(1, min(max_cards + 1, len(active_cards) + 1)):
        for card_combo in combinations(active_cards, num_cards):
            # Try all possible category assignments
            assignment = optimize_category_assignment(
                cards=card_combo,
                categories=categories
            )

            if assignment is None:
                continue

            total_points, total_fees, combo_details = assignment

            net_value = total_points - total_fees

            if net_value > best_net_value:
                best_net_value = net_value
                best_combo = combo_details
                best_total_points = total_points
                best_total_fees = total_fees

    # Build response
    combo_cards = []
    for detail in best_combo:
        combo_cards.append(ComboCardPoints(
            card_id=detail["card_id"],
            card_name=detail["card_name"],
            bank=detail["bank"],
            assigned_category=detail["category"],
            category_spending=detail["spending"],
            points_earned=round(detail["points"], 2),
            annual_fee=detail["annual_fee"]
        ))

    # Get best single card for comparison
    single_rec = get_single_recommendation(
        active_cards, monthly_food, monthly_travel, monthly_shopping, monthly_other
    )

    total_spending = (monthly_food + monthly_travel + monthly_shopping + monthly_other) * 12

    return ComboRecommendationResponse(
        card_combination=combo_cards,
        total_annual_points=round(best_total_points, 2),
        total_annual_fees=round(best_total_fees, 2),
        net_value=round(best_net_value, 2),
        total_annual_spending=round(total_spending, 2),
        comparison_single_card=single_rec.recommended_card,
        savings_vs_single=round(best_net_value - single_rec.recommended_card.net_value, 2),
        recommendation_type="combo"
    )


def optimize_category_assignment(
    cards: Tuple[CreditCard, ...],
    categories: Dict[str, float]
) -> Optional[Tuple[float, float, List[Dict]]]:
    """
    Optimally assign categories to cards in a combination.

    Uses a greedy approach: assign each category to the card that
    gives the highest reward rate for that category.

    Args:
        cards: Tuple of cards in the combination
        categories: Dictionary of category names to monthly spending

    Returns:
        Tuple of (total_points, total_fees, assignment_details) or None
    """
    if not cards:
        return None

    category_rates = {
        "food": "food_reward_rate",
        "travel": "travel_reward_rate",
        "shopping": "shopping_reward_rate",
        "other": "other_reward_rate"
    }

    assignment = []
    total_points = 0
    total_fees = sum(c.annual_fee for c in cards)

    # Track which cards are used (to avoid duplicate fee counting)
    used_cards = set()

    for category, spending in categories.items():
        if spending <= 0:
            continue

        rate_attr = category_rates.get(category, "other_reward_rate")

        # Find best card for this category
        best_card = None
        best_rate = 0

        for card in cards:
            rate = getattr(card, rate_attr, 0)
            if rate > best_rate:
                best_rate = rate
                best_card = card

        if best_card:
            monthly_points = spending * best_rate
            annual_points = monthly_points * 12

            # Apply monthly cap if exists
            if best_card.monthly_cap > 0:
                # Check if we've already assigned spending to this card
                existing = [a for a in assignment if a["card_id"] == best_card.id]
                if existing:
                    existing_monthly = sum(a["spending"] for a in existing) / 12
                    remaining_cap = best_card.monthly_cap - (existing_monthly * getattr(best_card, rate_attr, 0))
                    if remaining_cap <= 0:
                        continue  # Skip, cap reached
                    monthly_points = min(monthly_points, remaining_cap)
                    annual_points = monthly_points * 12

            total_points += annual_points

            assignment.append({
                "card_id": best_card.id,
                "card_name": best_card.name,
                "bank": best_card.bank,
                "category": category,
                "spending": round(spending * 12, 2),  # Annual spending
                "points": annual_points,
                "annual_fee": best_card.annual_fee if best_card.id not in used_cards else 0
            })

            used_cards.add(best_card.id)

    return total_points, total_fees, assignment


def get_cards_by_filter(
    cards: List[CreditCard],
    min_reward_rate: Optional[float] = None,
    max_annual_fee: Optional[float] = None,
    bank: Optional[str] = None
) -> List[CreditCard]:
    """
    Filter cards based on criteria.

    Args:
        cards: List of cards to filter
        min_reward_rate: Minimum average reward rate
        max_annual_fee: Maximum annual fee
        bank: Filter by bank name

    Returns:
        Filtered list of cards
    """
    result = cards

    if bank:
        result = [c for c in result if bank.lower() in c.bank.lower()]

    if max_annual_fee is not None:
        result = [c for c in result if c.annual_fee <= max_annual_fee]

    if min_reward_rate is not None:
        result = [
            c for c in result
            if (c.food_reward_rate + c.travel_reward_rate + c.shopping_reward_rate) / 3 >= min_reward_rate
        ]

    return result


def simulate_monthly_rewards(
    card: CreditCard,
    spending_history: List[Dict[str, float]]
) -> Dict[str, float]:
    """
    Simulate rewards over multiple months based on spending history.

    Args:
        card: The credit card to simulate
        spending_history: List of monthly spending data

    Returns:
        Dictionary with total points, average monthly points, and breakdown
    """
    total_points = 0
    monthly_points = []

    for month in spending_history:
        month_points = (
            month.get("food", 0) * card.food_reward_rate +
            month.get("travel", 0) * card.travel_reward_rate +
            month.get("shopping", 0) * card.shopping_reward_rate +
            month.get("other", 0) * card.other_reward_rate
        )

        if card.monthly_cap > 0:
            month_points = min(month_points, card.monthly_cap)

        monthly_points.append(month_points)
        total_points += month_points

    # Add welcome bonus if first month exists
    if spending_history and card.welcome_bonus > 0:
        total_points += card.welcome_bonus

    return {
        "total_points": round(total_points, 2),
        "average_monthly_points": round(total_points / len(monthly_points), 2) if monthly_points else 0,
        "months_simulated": len(monthly_points),
        "welcome_bonus_applied": card.welcome_bonus > 0
    }
