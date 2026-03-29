"""
Credit Card Points Optimization System - Main Application

A production-ready FastAPI application for credit card recommendations.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse

from .core.config import settings
from .core.database import engine, Base
from .api.auth import router as auth_router
from .api.cards import router as cards_router
from .api.recommendations import router as recommendations_router

# Import models to ensure they're registered with Base
from .models import user, card, recommendation

# Create database tables
Base.metadata.create_all(bind=engine)


def create_application() -> FastAPI:
    """
    Create and configure the FastAPI application.

    Returns:
        Configured FastAPI application instance
    """
    app = FastAPI(
        title="Credit Card Points Optimization System",
        description="""
## API Documentation

This API provides credit card recommendations based on user spending patterns.

### Features:
- **User Authentication**: Secure JWT-based authentication
- **Single Card Recommendations**: Find the best single card for your spending
- **Multi-Card Optimization**: Discover optimal card combinations
- **Card Management**: Browse and filter available credit cards
- **Admin Features**: Manage card database (requires admin privileges)

### Authentication:
1. Register using `/auth/signup`
2. Login using `/auth/login` to get JWT token
3. Include token in Authorization header: `Bearer <token>`
        """,
        version="1.0.0",
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # Configure CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(auth_router, prefix="/api")
    app.include_router(cards_router, prefix="/api")
    app.include_router(recommendations_router, prefix="/api")

    # Health check endpoint
    @app.get("/health")
    def health_check():
        """Health check endpoint for monitoring."""
        return {"status": "healthy", "version": "1.0.0"}

    # Root endpoint
    @app.get("/")
    def root():
        """Root endpoint with API information."""
        return {
            "message": "Credit Card Points Optimization System API",
            "docs": "/docs",
            "health": "/health"
        }

    # Global exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request, exc):
        """Handle unexpected exceptions gracefully."""
        return JSONResponse(
            status_code=500,
            content={"detail": "An unexpected error occurred. Please try again later."}
        )

    return app


# Create application instance
app = create_application()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )
