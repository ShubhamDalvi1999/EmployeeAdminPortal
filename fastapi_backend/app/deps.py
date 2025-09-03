from __future__ import annotations

from typing import Generator
from fastapi import Depends
from pymongo import MongoClient
from sqlalchemy.orm import Session
from .core.config import settings
from .db import get_db
from .repositories.interface import AbstractEmployeeRepository
from .repositories.sql_repo import SqlAlchemyEmployeeRepository
from .repositories.mongo_repo import MongoEmployeeRepository


def get_employee_repository(db: Session = Depends(get_db)) -> AbstractEmployeeRepository:
    if settings.repo_backend.lower() == "mongo":
        client = MongoClient(settings.mongo_url)
        collection = client[settings.mongo_db][settings.mongo_collection]
        return MongoEmployeeRepository(collection)
    # default to SQLAlchemy/SQL Server/SQLite
    return SqlAlchemyEmployeeRepository(db)


