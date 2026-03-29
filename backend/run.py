"""
Entry point for running the FastAPI application.

Usage:
    python run.py              # Run with uvicorn
    python run.py --seed       # Run and seed database
"""
import sys
import uvicorn

from app.core.config import settings


def main():
    """Run the FastAPI application."""
    seed = "--seed" in sys.argv

    if seed:
        print("Seeding database...")
        from seed_data import seed_credit_cards
        from app.core.database import SessionLocal

        db = SessionLocal()
        try:
            seed_credit_cards(db)
        finally:
            db.close()

    print(f"Starting server at http://{settings.HOST}:{settings.PORT}")
    print(f"API Docs: http://{settings.HOST}:{settings.PORT}/docs")

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )


if __name__ == "__main__":
    main()
