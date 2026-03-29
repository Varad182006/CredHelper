"""
Pydantic schemas for recommendation requests and responses.
"""
from pydantic import BaseModel, Field
from typing import Optional, List


class SpendingInput(BaseModel):
    """Schema for user spending input."""

    monthly_food: float = Field(..., ge=0, description="Monthly spending on food/dining")
    monthly_travel: float = Field(..., ge=0, description="Monthly spending on travel")
    monthly_shopping: float = Field(..., ge=0, description="Monthly shopping spending")
    monthly_other: float = Field(default=0, ge=0, description="Other monthly spending")


class CardPoints(BaseModel):
    """Schema for card points breakdown."""

    card_id: int
    card_name: str
    bank: str
    food_points: float
    travel_points: float
    shopping_points: float
    other_points: float
    total_annual_points: float
    annual_fee: float
    welcome_bonus: int
    net_value: float  # Points value minus fees


class RecommendationResponse(BaseModel):
    """Schema for single card recommendation response."""

    recommended_card: CardPoints
    all_cards_ranking: List[CardPoints]
    total_annual_spending: float
    recommendation_type: str = "single"


class ComboCardPoints(BaseModel):
    """Schema for a card in a combo recommendation."""

    card_id: int
    card_name: str
    bank: str
    assigned_category: str  # "food", "travel", "shopping", "other"
    category_spending: float
    points_earned: float
    annual_fee: float


class ComboRecommendationResponse(BaseModel):
    """Schema for combo (multi-card) recommendation response."""

    card_combination: List[ComboCardPoints]
    total_annual_points: float
    total_annual_fees: float
    net_value: float
    total_annual_spending: float
    comparison_single_card: Optional[CardPoints] = None
    savings_vs_single: float = 0
    recommendation_type: str = "combo"
