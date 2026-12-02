#this file tells how the input and output structure must look like for the API endpoints. It is used to validate the input and output data.

from datetime import date
from pydantic import BaseModel, Field


class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0, description="Must be greater than 0")
    category: str = Field(..., min_length=1, max_length=50)
    spent_on: date

class ExpenseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    amount: float | None = Field(default=None, gt=0, description="Must be greater than 0")
    category: str | None = Field(default=None, min_length=1, max_length=50)
    spent_on: date | None = None

class ExpenseResponse(ExpenseCreate):
    id: int

class BudgetCreate(BaseModel):
    category: str = Field(..., min_length=1, max_length=50)
    monthly_limit: float = Field(..., gt=0, description="Budget limit must be greater than 0")


class BudgetResponse(BudgetCreate):
    id: int


class BudgetSummaryItem(BaseModel):
    category: str
    monthly_limit: float
    total_spent: float
    remaining: float
    status: str