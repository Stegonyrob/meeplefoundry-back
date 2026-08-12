# app/core/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
from app.core.config import settings

# Pylance validará que settings.DATABASE_URL exista en tu config.py
engine = create_engine(
    settings.DATABASE_URL,
    pool_pre_ping=True  # Verifica conexiones muertas automáticamente
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
