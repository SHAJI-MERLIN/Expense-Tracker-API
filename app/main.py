from fastapi import FastAPI, status

from app.core.config import settings
from app.db.database import Base, engine
from app.routers import budgets, expenses

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, version="0.1.0")

app.include_router(expenses.router)
app.include_router(budgets.router)


@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "ok", "environment": settings.environment}