from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .db import Base, engine
from .api.employees import router as employees_router
from .deps import get_employee_repository
from .seed import seed_if_empty


def create_app() -> FastAPI:
    Base.metadata.create_all(bind=engine)

    app = FastAPI(title="Employee Admin Portal API (FastAPI)", version="v1")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_allow_origins,
        allow_credentials=settings.cors_allow_credentials,
        allow_methods=settings.cors_allow_methods,
        allow_headers=settings.cors_allow_headers,
    )

    @app.get("/")
    def root():
        return {"message": "Employee Admin Portal API (FastAPI)"}

    app.include_router(employees_router)

    # Health and info endpoint
    @app.get("/health")
    def health():
        return {"status": "ok", "repo_backend": settings.repo_backend}

    # Optional seeding on startup
    if settings.seed_on_start:
        # Dependency approach outside request context: instantiate repo directly
        if settings.repo_backend.lower() == "mongo":
            from pymongo import MongoClient
            client = MongoClient(settings.mongo_url)
            collection = client[settings.mongo_db][settings.mongo_collection]
            # Ensure unique (sparse) index on email, similar to SQL filtered unique index
            try:
                collection.create_index("email", unique=True, sparse=True)
            except Exception:
                pass
            from .repositories.mongo_repo import MongoEmployeeRepository
            repo = MongoEmployeeRepository(collection)
        else:
            from sqlalchemy.orm import Session, sessionmaker
            from .db import SessionLocal
            from .repositories.sql_repo import SqlAlchemyEmployeeRepository
            with SessionLocal() as db:  # type: ignore
                repo = SqlAlchemyEmployeeRepository(db)
                seed_if_empty(repo)
        # For Mongo, run seed with constructed repo
        if settings.repo_backend.lower() == "mongo":
            seed_if_empty(repo)  # type: ignore

    return app


