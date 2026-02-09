from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

engine = create_engine(settings.DATABASE_URL, echo=settings.DEBUG, future=True)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    future=True
)

Base = declarative_base()

def get_db():
    """
    Provides a database session to route functions.
    Usage:
        @Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
