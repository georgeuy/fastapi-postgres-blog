from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.core.config import settings


engine = create_engine(settings.DATABASE_URL, echo=True, future=True)

SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False,
    autoflush=False,
)
