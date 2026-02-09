from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Osztály"
    DEBUG: bool = True

    # PostgreSQL URL (for Docker, change user/password/db if needed)
    DATABASE_URL: str = "postgresql+psycopg2://osztaly:osztaly@localhost:5432/osztaly"

    # JWT settings
    JWT_SECRET: str = "CHANGE_ME"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60 * 24  # 24h

    class Config:
        env_file = ".env"


settings = Settings()
