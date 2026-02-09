from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Osztály"
    DEBUG: bool = True

    DATABASE_URL: str = "postgresql+psycopg2://osztaly:osztaly@localhost:5432/osztaly"

    JWT_SECRET: str = "CHANGE_ME"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_MINUTES: int = 60 * 24

    class Config:
        env_file = ".env"

settings = Settings()
