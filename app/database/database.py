from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]


# SQLite database file
DATABASE_PATH = BASE_DIR / "data" / "phishguard.db"


# Ensure the data directory exists
DATABASE_PATH.parent.mkdir(
    parents=True,
    exist_ok=True
)


# SQLite connection URL
DATABASE_URL = f"sqlite:///{DATABASE_PATH}"


# Database engine
engine = create_engine(
    DATABASE_URL,
    connect_args={
        "check_same_thread": False
    }
)


# Database session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# Base class for SQLAlchemy models
Base = declarative_base()


def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


def create_database_tables():

    from app.database import models

    Base.metadata.create_all(
        bind=engine
    )
