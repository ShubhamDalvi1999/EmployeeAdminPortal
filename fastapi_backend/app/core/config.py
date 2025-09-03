from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List, Optional


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="FASTAPI_",
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
    database_url: str = "sqlite:///./employees.db"
    # Repository selection: "sql" or "mongo"
    repo_backend: str = "sql"
    # Mongo connection (used when repo_backend == "mongo")
    mongo_url: str = "mongodb://localhost:27017"
    mongo_db: str = "EmployeeAdminPortal"
    mongo_collection: str = "Employees"

    # Seed defaults on startup when true
    seed_on_start: bool = False

    # Optional reference vars for SQL (to avoid validation errors when present)
    sql_server: Optional[str] = None
    sql_database: Optional[str] = None
    sql_table_employees: Optional[str] = None
    cors_allow_origins: List[str] = ["*"]
    cors_allow_credentials: bool = True
    cors_allow_methods: List[str] = ["*"]
    cors_allow_headers: List[str] = ["*"]


settings = Settings()


