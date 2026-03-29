# Quick Start Guide

Get the Credit Card Points Optimization System running in 5 minutes!

## Prerequisites

Make sure you have installed:
- [Python 3.9+](https://www.python.org/downloads/)
- [Node.js 18+](https://nodejs.org/)
- [PostgreSQL 13+](https://www.postgresql.org/download/)

## Step 1: Database Setup

```bash
# Create the database
createdb credit_card_db

# If createdb is not available, use psql:
# psql -U postgres
# CREATE DATABASE credit_card_db;
# \q
```

## Step 2: Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Mac/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env

# Edit .env and update DATABASE_URL if needed

# Seed the database with credit card data
python seed_data.py

# Start the backend server
python run.py
```

Backend is now running at: http://localhost:8000
API Docs: http://localhost:8000/docs

## Step 3: Frontend Setup

```bash
# Open a NEW terminal window

# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

Frontend is now running at: http://localhost:5173

## Step 4: Use the Application

1. Open http://localhost:5173 in your browser
2. Click "Sign up" to create an account
3. Enter your spending in the dashboard
4. Get personalized card recommendations!

## Troubleshooting

### Backend won't start
- Ensure PostgreSQL is running: `pg_isready`
- Check database exists: `psql -l | grep credit_card_db`
- Verify .env has correct DATABASE_URL

### Frontend shows connection error
- Ensure backend is running on port 8000
- Check VITE_API_URL in frontend/.env

### Database errors
- Run migrations: `cd backend && source venv/bin/activate && alembic upgrade head`

## Default Test Account

You can create any account, or use these credentials for testing:
- Username: `testuser`
- Email: `test@example.com`
- Password: `testpass123`

(Create this via the signup page)

## Sample Spending Data

For testing, try these monthly amounts:
- Food & Dining: ₹8,000
- Travel: ₹5,000
- Shopping: ₹15,000
- Other: ₹3,000

This should recommend cards like:
- **Single Card**: HDFC Regalia Gold or SBI Prime
- **Combo**: Use Amex Gold for food + ICICI Amazon Pay for shopping

---

Happy optimizing! 🚀
