# Smart Expense & Budget Tracker API

A RESTful backend API built with **FastAPI**, **SQLAlchemy**, and **SQLite** to track daily expenses, set category-wise budgets, and monitor spending alerts in real time.

## Features
- **Expense Management:** Create, read, update (`PATCH`), delete, and filter expenses by category.
- **Category Budgets:** Set spending limits per category with duplicate protection (`409 Conflict`).
- **Smart Budget Summary:** Calculates total spent, remaining balance, and alert status (`ok`, `warning`, `exceeded`) using SQL aggregation.
- **Interactive API Docs:** Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`).
- **Automated Testing:** Endpoint test suite powered by `pytest` and FastAPI's `TestClient`.

## Tech Stack
- **Framework:** FastAPI
- **ORM & Database:** SQLAlchemy + SQLite
- **Validation:** Pydantic
- **Testing:** Pytest

## Project Structure
```text
├── app/
│   ├── core/          # App configuration
│   ├── db/            # Database connection & session setup
│   ├── routers/       # Modular expense and budget routes
│   ├── main.py        # FastAPI app entry point
│   ├── models.py      # SQLAlchemy ORM models
│   └── schemas.py     # Pydantic request/response schemas
├── tests/
│   └── test_api.py    # Automated API tests
└── requirements.txt
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone [https://github.com/SHAJI-MERLIN/Expense-Tracker-API.git](https://github.com/SHAJI-MERLIN/Expense-Tracker-API.git)
   cd Expense-Tracker-API
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   # Windows (Git Bash):
   source .venv/Scripts/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the API server**
   ```bash
   uvicorn app.main:app --reload
   ```
   Open `http://127.0.0.1:8000/docs` in your browser to explore and test the endpoints.

## Running Tests
```bash
PYTHONPATH=. pytest -v
```

## Key API Endpoints
| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check endpoint |
| `POST` | `/expenses/` | Add a new expense |
| `GET` | `/expenses/` | List all expenses (supports `?category=...`) |
| `PATCH` | `/expenses/{id}` | Partially update an expense |
| `DELETE` | `/expenses/{id}` | Delete an expense |
| `POST` | `/budgets/` | Set a category budget |
| `GET` | `/budgets/summary` | View spending vs. budget limits and alerts |
