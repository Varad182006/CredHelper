"""
Credit Card model for storing card information and reward rates.
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from datetime import datetime

from ..core.database import Base


class CreditCard(Base):
    """Credit card model with reward rates for different categories."""

    __tablename__ = "credit_cards"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    bank = Column(String(50), nullable=False)
    card_type = Column(String(50))  # e.g., "Premium", "Classic", "Platinum"

    # Reward rates (points per currency unit spent)
    food_reward_rate = Column(Float, default=1.0)
    travel_reward_rate = Column(Float, default=1.0)
    shopping_reward_rate = Column(Float, default=1.0)
    other_reward_rate = Column(Float, default=0.5)

    # Card fees and benefits
    annual_fee = Column(Float, default=0.0)
    joining_fee = Column(Float, default=0.0)
    fee_waiver_condition = Column(String(255))  # e.g., "Spend 2L annually"

    # Additional features
    welcome_bonus = Column(Integer, default=0)  # Bonus points on first spend
    monthly_cap = Column(Integer, default=0)  # Max points per month (0 = unlimited)

    # Status
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<CreditCard(id={self.id}, name='{self.name}', bank='{self.bank}')>"

    def calculate_annual_points(self, monthly_food: float, monthly_travel: float, monthly_shopping: float) -> float:
        """
        Calculate annual reward points for given monthly spending.

        Args:
            monthly_food: Monthly spending on food
            monthly_travel: Monthly spending on travel
            monthly_shopping: Monthly shopping spending

        Returns:
            Total annual reward points
        """
        monthly_points = (
            monthly_food * self.food_reward_rate +
            monthly_travel * self.travel_reward_rate +
            monthly_shopping * self.shopping_reward_rate
        )

        # Apply monthly cap if exists
        if self.monthly_cap > 0:
            monthly_points = min(monthly_points, self.monthly_cap)

        annual_points = monthly_points * 12
        annual_points += self.welcome_bonus  # One-time bonus

        return annual_points

    def get_effective_annual_cost(self) -> float:
        """Get effective annual cost after first year (joining fee waived)."""
        return self.annual_fee
