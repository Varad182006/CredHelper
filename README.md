# Credit Card Points Optimization System

A production-ready web application that recommends the best credit card or combination of cards based on user spending patterns. Built with React + Vite frontend and FastAPI backend.

![Dashboard Preview](./docs/dashboard-preview.png)

## Features

### Core Functionality
- **Single Card Recommendation**: Find the best single credit card for your spending pattern
- **Multi-Card Optimization**: Discover optimal 2-card combinations to maximize rewards
- **Real-time Analysis**: Get instant recommendations based on your monthly spending
- **Visual Comparisons**: Interactive charts showing reward distributions and savings

### Authentication
- Secure JWT-based authentication
- Password hashing with bcrypt
- Protected routes and session management

### Credit Card Database
- 20+ real credit cards from major Indian banks
- Cards from HDFC, SBI, ICICI, Axis, Amex, Standard Chartered, Citi, and IndusInd
- Detailed reward rates for Food, Travel, Shopping, and Other categories
- Filter by bank, annual fee, and card type

### Admin Features
- Add/edit/delete credit cards (requires admin privileges)
- Card statistics and analytics
- Monthly reward simulation

## Tech Stack

### Frontend
- **React 18** with Vite for fast development
- **Tailwind CSS** for modern, responsive UI
- **Recharts** for data visualization
- **React Router** for navigation
- **Axios** for API communication
- Custom Context API for state management

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **PostgreSQL** - Production-ready database
- **Pydantic** - Data validation
- **JWT** - Secure authentication
- **bcrypt** - Password hashing

## Project Structure

```
credit/
├── backend/
│   ├── app/
│   │   ├── api/           # API route handlers
│   │   │   ├── auth.py
│   │   │   ├── cards.py
│   │   │   └── recommendations.py
│   │   ├── core/          # Core configuration
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   └── security.py
│   │   ├── models/        # SQLAlchemy models
│   │   │   ├── user.py
│   │   │   ├── card.py
│   │   │   └── recommendation.py
│   │   ├── schemas/       # Pydantic schemas
│   │   │   ├── user.py
│   │   │   ├── card.py
│   │   │   └── recommendation.py
│   │   ├── utils/         # Utility functions
│   │   │   └── recommendation_engine.py
│   │   └── main.py        # FastAPI application
│   ├── data/              # Database files
│   ├── requirements.txt   # Python dependencies
│   ├── seed_data.py       # Database seeding script
│   └── run.py             # Application entry point
│
├── frontend/
│   ├── src/
│   │   ├── components/    # React components
│   │   │   ├── CardList.jsx
│   │   │   ├── ComboResult.jsx
│   │   │   ├── ComparisonChart.jsx
│   │   │   ├── ProtectedRoute.jsx
│   │   │   ├── RecommendationResult.jsx
│   │   │   ├── RewardChart.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   └── SpendingForm.jsx
│   │   ├── context/       # React Context
│   │   │   ├── AuthContext.jsx
│   │   │   └── CardContext.jsx
│   │   ├── pages/         # Page components
│   │   │   ├── Login.jsx
│   │   │   ├── Signup.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   └── CardsPage.jsx
│   │   ├── utils/         # Utilities
│   │   │   └── api.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
└── README.md
```

## API Endpoints

### Authentication
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/signup` | Register new user |
| POST | `/api/auth/login` | Login user |
| GET | `/api/auth/me` | Get current user |

### Credit Cards
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/cards` | Get all cards (with filters) |
| GET | `/api/cards/{id}` | Get specific card |
| POST | `/api/cards` | Create card (admin) |
| PUT | `/api/cards/{id}` | Update card (admin) |
| DELETE | `/api/cards/{id}` | Delete card (admin) |
| GET | `/api/cards/stats/summary` | Get card statistics |

### Recommendations
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/recommend` | Get single card recommendation |
| POST | `/api/recommend/combo` | Get multi-card recommendation |
| POST | `/api/recommend/compare` | Compare specific cards |
| GET | `/api/recommend/cards/list` | Get cards for recommendation |

## Setup Instructions

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 13+

### Step 1: Database Setup

```bash
# Create PostgreSQL database
createdb credit_card_db

# Or using psql
psql -U postgres
CREATE DATABASE credit_card_db;
\q
```

### Step 2: Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env with your database credentials

# Seed the database with card data
python seed_data.py

# Run the server
python run.py
# Or: uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### Step 3: Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at `http://localhost:5173`

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/credit_card_db
SECRET_KEY=your-super-secret-key-change-in-production-min-32-chars
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
HOST=0.0.0.0
PORT=8000
DEBUG=True
CORS_ORIGINS=http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173
```

### Frontend (.env)
```env
VITE_API_URL=http://localhost:8000/api
```

## Usage Guide

### 1. Create an Account
- Navigate to `/signup`
- Enter username, email, and password
- Click "Create Account"

### 2. Login
- Navigate to `/login`
- Enter your credentials
- Click "Sign In"

### 3. Get Recommendations
- Go to the Dashboard
- Enter your monthly spending in each category:
  - Food & Dining
  - Travel
  - Shopping
  - Other
- Click "Get Recommendations"

### 4. View Results
- **Best Single Card**: Shows the optimal single card with points breakdown
- **Card Combination**: Shows the best 2-card strategy with category assignments
- **Charts**: Visual comparison of cards and potential savings

### 5. Browse Cards
- Go to "All Cards" page
- Filter by bank, annual fee, or card type
- View detailed reward rates for each card

## Optimization Algorithm

The recommendation engine uses a greedy optimization approach:

1. **Single Card**: Calculates total annual points for each card based on spending, ranks by net value (points - fees)

2. **Combo Optimization**:
   - Tries all possible card combinations (up to 2 cards)
   - For each combination, assigns each spending category to the card with the highest reward rate
   - Applies monthly caps if applicable
   - Selects the combination with maximum net value

3. **Category Assignment**: Each category (food, travel, shopping, other) is independently assigned to the card offering the highest reward rate for that category

## Sample Credit Cards Included

| Bank | Card | Food | Travel | Shopping | Annual Fee |
|------|------|------|--------|----------|------------|
| HDFC | Regalia Gold | 4x | 4x | 4x | ₹2,500 |
| HDFC | Diners Club Black | 10x | 10x | 5x | ₹10,000 |
| SBI | Elite | 5x | 5x | 1x | ₹4,999 |
| SBI | SimplyCLICK | 1x | 1x | 10x | ₹499 |
| ICICI | Amazon Pay | 2x | 1x | 5x | Free |
| Axis | Magnus | 12x | 12x | 12x | ₹12,500 |
| Axis | Ace | 4x | 1x | 1.5x | Free |
| Amex | Gold | 20x | 6x | 4x | ₹4,500 |
| SC | Ultimate | 10x | 10x | 3x | ₹3,000 |

## Troubleshooting

### Database Connection Error
- Ensure PostgreSQL is running
- Check DATABASE_URL in backend/.env
- Verify database exists

### CORS Error
- Ensure backend CORS_ORIGINS includes frontend URL
- Check frontend is running on expected port

### Authentication Issues
- Clear browser localStorage
- Re-login to get fresh token
- Check SECRET_KEY matches in environment

## Development

### Running Tests
```bash
# Backend (add pytest)
cd backend
pytest

# Frontend
cd frontend
npm test
```

### Building for Production
```bash
# Frontend
cd frontend
npm run build

# The built files will be in dist/
# Serve with any static file server or integrate with backend
```

## Security Considerations

- Passwords are hashed using bcrypt
- JWT tokens expire after 30 minutes (configurable)
- CORS is configured for specific origins
- SQL injection prevented via SQLAlchemy ORM
- Input validation with Pydantic schemas

## Future Enhancements

- [ ] User spending history tracking
- [ ] Personalized insights and tips
- [ ] Card application links
- [ ] Reward redemption optimization
- [ ] Spending category customization
- [ ] Email notifications for fee waivers
- [ ] Mobile app version

## License

This project is created for educational purposes.

## Support

For issues or questions, please create an issue in the repository.

---

**Built with ❤️ using React, FastAPI, and PostgreSQL**
