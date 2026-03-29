"""
Database Seed Script

Populates the database with realistic credit card data from major Indian banks.
Run this script after setting up the database to populate initial data.

Usage:
    python seed_data.py
"""
import sys
from sqlalchemy.orm import Session

# Add parent directory to path for imports
sys.path.insert(0, '.')

from app.core.database import SessionLocal, engine, Base
from app.models.card import CreditCard

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)


def seed_credit_cards(db: Session):
    """Seed database with realistic credit card data."""

    cards = [
        # HDFC Bank Cards
        CreditCard(
            name="HDFC Regalia Gold",
            bank="HDFC Bank",
            card_type="Premium",
            food_reward_rate=4.0,
            travel_reward_rate=4.0,
            shopping_reward_rate=4.0,
            other_reward_rate=1.0,
            annual_fee=2500,
            joining_fee=2500,
            fee_waiver_condition="Spend ₹3,00,000 annually",
            welcome_bonus=5000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="HDFC Diners Club Black",
            bank="HDFC Bank",
            card_type="Super Premium",
            food_reward_rate=10.0,
            travel_reward_rate=10.0,
            shopping_reward_rate=5.0,
            other_reward_rate=2.0,
            annual_fee=10000,
            joining_fee=10000,
            fee_waiver_condition="Spend ₹5,00,000 annually",
            welcome_bonus=15000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="HDFC Millennia",
            bank="HDFC Bank",
            card_type="Classic",
            food_reward_rate=3.3,
            travel_reward_rate=3.3,
            shopping_reward_rate=3.3,
            other_reward_rate=1.0,
            annual_fee=500,
            joining_fee=500,
            fee_waiver_condition="Spend ₹50,000 annually",
            welcome_bonus=1000,
            monthly_cap=1000,
            is_active=True
        ),
        CreditCard(
            name="HDFC MoneyBack+",
            bank="HDFC Bank",
            card_type="Classic",
            food_reward_rate=2.0,
            travel_reward_rate=2.0,
            shopping_reward_rate=5.0,
            other_reward_rate=1.0,
            annual_fee=500,
            joining_fee=500,
            fee_waiver_condition="First year free, spend ₹50,000 annually",
            welcome_bonus=500,
            monthly_cap=0,
            is_active=True
        ),

        # SBI Cards
        CreditCard(
            name="SBI Elite",
            bank="SBI Card",
            card_type="Premium",
            food_reward_rate=5.0,
            travel_reward_rate=5.0,
            shopping_reward_rate=1.0,
            other_reward_rate=1.0,
            annual_fee=4999,
            joining_fee=4999,
            fee_waiver_condition="Spend ₹3,00,000 annually",
            welcome_bonus=10000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="SBI SimplyCLICK",
            bank="SBI Card",
            card_type="Classic",
            food_reward_rate=1.0,
            travel_reward_rate=1.0,
            shopping_reward_rate=10.0,
            other_reward_rate=1.0,
            annual_fee=499,
            joining_fee=499,
            fee_waiver_condition="Spend ₹1,00,000 annually",
            welcome_bonus=500,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="SBI Prime",
            bank="SBI Card",
            card_type="Premium",
            food_reward_rate=6.0,
            travel_reward_rate=6.0,
            shopping_reward_rate=6.0,
            other_reward_rate=2.0,
            annual_fee=2999,
            joining_fee=2999,
            fee_waiver_condition="Spend ₹2,00,000 annually",
            welcome_bonus=5000,
            monthly_cap=0,
            is_active=True
        ),

        # ICICI Bank Cards
        CreditCard(
            name="ICICI Amazon Pay",
            bank="ICICI Bank",
            card_type="Classic",
            food_reward_rate=2.0,
            travel_reward_rate=1.0,
            shopping_reward_rate=5.0,
            other_reward_rate=1.0,
            annual_fee=0,
            joining_fee=0,
            fee_waiver_condition="Lifetime free",
            welcome_bonus=500,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="ICICI Sapphiro",
            bank="ICICI Bank",
            card_type="Premium",
            food_reward_rate=4.0,
            travel_reward_rate=8.0,
            shopping_reward_rate=4.0,
            other_reward_rate=2.0,
            annual_fee=3500,
            joining_fee=3500,
            fee_waiver_condition="Spend ₹3,00,000 annually",
            welcome_bonus=7500,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="ICICI Coral",
            bank="ICICI Bank",
            card_type="Classic",
            food_reward_rate=2.0,
            travel_reward_rate=2.0,
            shopping_reward_rate=2.0,
            other_reward_rate=1.0,
            annual_fee=500,
            joining_fee=500,
            fee_waiver_condition="Spend ₹50,000 annually",
            welcome_bonus=250,
            monthly_cap=0,
            is_active=True
        ),

        # Axis Bank Cards
        CreditCard(
            name="Axis Magnus",
            bank="Axis Bank",
            card_type="Super Premium",
            food_reward_rate=12.0,
            travel_reward_rate=12.0,
            shopping_reward_rate=12.0,
            other_reward_rate=4.0,
            annual_fee=12500,
            joining_fee=12500,
            fee_waiver_condition="Spend ₹15,00,000 annually",
            welcome_bonus=25000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="Axis Ace",
            bank="Axis Bank",
            card_type="Classic",
            food_reward_rate=4.0,
            travel_reward_rate=1.0,
            shopping_reward_rate=1.5,
            other_reward_rate=1.5,
            annual_fee=0,
            joining_fee=0,
            fee_waiver_condition="Lifetime free",
            welcome_bonus=500,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="Axis Flipkart",
            bank="Axis Bank",
            card_type="Classic",
            food_reward_rate=1.5,
            travel_reward_rate=1.5,
            shopping_reward_rate=5.0,
            other_reward_rate=1.5,
            annual_fee=500,
            joining_fee=500,
            fee_waiver_condition="Spend ₹50,000 annually",
            welcome_bonus=1000,
            monthly_cap=0,
            is_active=True
        ),

        # American Express
        CreditCard(
            name="Amex Gold",
            bank="American Express",
            card_type="Premium",
            food_reward_rate=20.0,
            travel_reward_rate=6.0,
            shopping_reward_rate=4.0,
            other_reward_rate=2.0,
            annual_fee=4500,
            joining_fee=4500,
            fee_waiver_condition="Spend ₹4,00,000 annually",
            welcome_bonus=10000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="Amex Platinum Travel",
            bank="American Express",
            card_type="Premium",
            food_reward_rate=5.0,
            travel_reward_rate=10.0,
            shopping_reward_rate=5.0,
            other_reward_rate=2.0,
            annual_fee=6000,
            joining_fee=6000,
            fee_waiver_condition="Spend ₹4,00,000 annually",
            welcome_bonus=15000,
            monthly_cap=0,
            is_active=True
        ),

        # Standard Chartered
        CreditCard(
            name="SC Ultimate",
            bank="Standard Chartered",
            card_type="Premium",
            food_reward_rate=10.0,
            travel_reward_rate=10.0,
            shopping_reward_rate=3.0,
            other_reward_rate=1.0,
            annual_fee=3000,
            joining_fee=3000,
            fee_waiver_condition="Spend ₹3,00,000 annually",
            welcome_bonus=5000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="SC DigiSmart",
            bank="Standard Chartered",
            card_type="Classic",
            food_reward_rate=10.0,
            travel_reward_rate=3.0,
            shopping_reward_rate=3.0,
            other_reward_rate=1.0,
            annual_fee=499,
            joining_fee=499,
            fee_waiver_condition="Spend ₹1,00,000 annually",
            welcome_bonus=1000,
            monthly_cap=500,
            is_active=True
        ),

        # Citi Bank
        CreditCard(
            name="Citi PremierMiles",
            bank="Citi Bank",
            card_type="Premium",
            food_reward_rate=2.0,
            travel_reward_rate=10.0,
            shopping_reward_rate=2.0,
            other_reward_rate=2.0,
            annual_fee=3000,
            joining_fee=3000,
            fee_waiver_condition="Spend ₹3,00,000 annually",
            welcome_bonus=8000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="Citi Rewards",
            bank="Citi Bank",
            card_type="Classic",
            food_reward_rate=4.0,
            travel_reward_rate=4.0,
            shopping_reward_rate=4.0,
            other_reward_rate=1.0,
            annual_fee=499,
            joining_fee=499,
            fee_waiver_condition="Lifetime free",
            welcome_bonus=2000,
            monthly_cap=5000,
            is_active=True
        ),

        # IndusInd Bank
        CreditCard(
            name="IndusInd Icon",
            bank="IndusInd Bank",
            card_type="Super Premium",
            food_reward_rate=8.0,
            travel_reward_rate=16.0,
            shopping_reward_rate=8.0,
            other_reward_rate=4.0,
            annual_fee=12500,
            joining_fee=12500,
            fee_waiver_condition="Spend ₹10,00,000 annually",
            welcome_bonus=20000,
            monthly_cap=0,
            is_active=True
        ),
        CreditCard(
            name="IndusInd Platinum",
            bank="IndusInd Bank",
            card_type="Classic",
            food_reward_rate=2.0,
            travel_reward_rate=2.0,
            shopping_reward_rate=2.0,
            other_reward_rate=1.0,
            annual_fee=500,
            joining_fee=500,
            fee_waiver_condition="First year free",
            welcome_bonus=500,
            monthly_cap=0,
            is_active=True
        ),
    ]

    # Check if cards already exist
    existing_count = db.query(CreditCard).count()
    if existing_count > 0:
        print(f"Database already has {existing_count} cards. Skipping seed.")
        return

    # Add all cards
    for card in cards:
        db.add(card)

    db.commit()
    print(f"Successfully seeded {len(cards)} credit cards!")

    # Print summary
    banks = db.query(CreditCard.bank).distinct().all()
    print(f"\nCards from {len(banks)} banks:")
    for bank in banks:
        count = db.query(CreditCard).filter(CreditCard.bank == bank[0]).count()
        print(f"  - {bank[0]}: {count} cards")


if __name__ == "__main__":
    print("Starting database seed...")
    db = SessionLocal()
    try:
        seed_credit_cards(db)
    finally:
        db.close()
