from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker, Session
from contextlib import contextmanager
from .core.config import settings


class Base(DeclarativeBase):
    pass

# Configure driver-specific options
connect_args = {}
if settings.database_url.startswith("sqlite"):
    # Needed for SQLite when using threads (uvicorn reload)
    connect_args["check_same_thread"] = False

engine = create_engine(
    settings.database_url,
    echo=False,
    future=True,
    pool_pre_ping=True,
    connect_args=connect_args,
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


