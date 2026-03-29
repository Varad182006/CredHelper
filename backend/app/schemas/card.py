"""
Pydantic schemas for credit card operations.
"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class CreditCardCreate(BaseModel):
    """Schema for creating a new credit card."""

    name: str = Field(..., min_length=1, max_length=100)
    bank: str = Field(..., min_length=1, max_length=50)
    card_type: Optional[str] = None

    # Reward rates
    food_reward_rate: float = Field(default=1.0, ge=0)
    travel_reward_rate: float = Field(default=1.0, ge=0)
    shopping_reward_rate: float = Field(default=1.0, ge=0)
    other_reward_rate: float = Field(default=0.5, ge=0)

    # Fees
    annual_fee: float = Field(default=0.0, ge=0)
    joining_fee: float = Field(default=0.0, ge=0)
    fee_waiver_condition: Optional[str] = None

    # Features
    welcome_bonus: int = Field(default=0, ge=0)
    monthly_cap: int = Field(default=0, ge=0)


class CreditCardUpdate(BaseModel):
    """Schema for updating a credit card."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    bank: Optional[str] = Field(None, min_length=1, max_length=50)
    card_type: Optional[str] = None

    # Reward rates
    food_reward_rate: Optional[float] = Field(None, ge=0)
    travel_reward_rate: Optional[float] = Field(None, ge=0)
    shopping_reward_rate: Optional[float] = Field(None, ge=0)
    other_reward_rate: Optional[float] = Field(None, ge=0)

    # Fees
    annual_fee: Optional[float] = Field(None, ge=0)
    joining_fee: Optional[float] = Field(None, ge=0)
    fee_waiver_condition: Optional[str] = None

    # Features
    welcome_bonus: Optional[int] = Field(None, ge=0)
    monthly_cap: Optional[int] = Field(None, ge=0)

    is_active: Optional[bool] = None


class CreditCardResponse(BaseModel):
    """Schema for credit card response data."""

    id: int
    name: str
    bank: str
    card_type: Optional[str]
    food_reward_rate: float
    travel_reward_rate: float
    shopping_reward_rate: float
    other_reward_rate: float
    annual_fee: float
    joining_fee: float
    fee_waiver_condition: Optional[str]
    welcome_bonus: int
    monthly_cap: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
