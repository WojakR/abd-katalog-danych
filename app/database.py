from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app.config import settings

engine = create_engine(settings.database_url, pool_pre_ping=True)

SessionLocal = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)

class Base(DeclarativeBase):
    """Klasa bazowa dla modeli SQLAlchemy (Krok 1)."""

def get_db():
    """Zależność FastAPI - jedna sesja na żądanie."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()