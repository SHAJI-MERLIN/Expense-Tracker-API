from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Smart Expense Tracker"
    environment: str = "development"
    database_url: str = "sqlite:///./expense_tracker.db"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()