from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models import Budget, Expense
from app.schemas import BudgetCreate, BudgetResponse, BudgetSummaryItem

router = APIRouter(prefix="/budgets", tags=["Budgets"])


@router.post("", response_model=BudgetResponse, status_code=status.HTTP_201_CREATED)
def create_budget(payload: BudgetCreate, db: Session = Depends(get_db)):
    existing = db.scalar(select(Budget).where(Budget.category == payload.category))
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Budget for category '{payload.category}' already exists",
        )

    new_budget = Budget(
        category=payload.category,
        monthly_limit=payload.monthly_limit,
    )
    db.add(new_budget)
    db.commit()
    db.refresh(new_budget)
    return new_budget


@router.get("", response_model=list[BudgetResponse], status_code=status.HTTP_200_OK)
def list_budgets(db: Session = Depends(get_db)):
    stmt = select(Budget).order_by(Budget.id)
    return db.scalars(stmt).all()


@router.get("/summary", response_model=list[BudgetSummaryItem], status_code=status.HTTP_200_OK)
def budget_summary(db: Session = Depends(get_db)):
    budgets = db.scalars(select(Budget).order_by(Budget.id)).all()
    summary: list[BudgetSummaryItem] = []

    for budget in budgets:
        total_spent = db.scalar(
            select(func.coalesce(func.sum(Expense.amount), 0.0)).where(
                Expense.category == budget.category
            )
        )
        spent_amount = float(total_spent or 0.0)
        remaining = round(budget.monthly_limit - spent_amount, 2)

        if spent_amount > budget.monthly_limit:
            budget_status = "exceeded"
        elif spent_amount >= 0.8 * budget.monthly_limit:
            budget_status = "warning"
        else:
            budget_status = "ok"

        summary.append(
            BudgetSummaryItem(
                category=budget.category,
                monthly_limit=budget.monthly_limit,
                total_spent=spent_amount,
                remaining=remaining,
                status=budget_status,
            )
        )

    return summary