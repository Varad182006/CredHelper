"""
User recommendation history model.
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

from ..core.database import Base


class UserRecommendation(Base):
    """Store user recommendation history for analytics."""

    __tablename__ = "user_recommendations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    user = relationship("User", back_populates="recommendations")

    # Spending input
    monthly_food = Column(Float)
    monthly_travel = Column(Float)
    monthly_shopping = Column(Float)

    # Recommendation result
    recommended_card_id = Column(Integer, ForeignKey("credit_cards.id"))
    recommended_points = Column(Float)
    recommendation_type = Column(String(50))  # "single" or "combo"

    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<UserRecommendation(id={self.id}, user_id={self.user_id})>"
