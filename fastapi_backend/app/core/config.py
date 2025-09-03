from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="FASTAPI_",
        env_file=".env",
        env_file_encoding="utf-8",
    )
    database_url: str = "sqlite:///./employees.db"
    # Repository selection: "sql" or "mongo"
    repo_backend: str = "sql"
    # Mongo connection (used when repo_backend == "mongo")
    mongo_url: str = "mongodb://localhost:27017"
    mongo_db: str = "EmployeeAdminPortal"
    mongo_collection: str = "Employees"
    cors_allow_origins: List[str] = ["*"]
    cors_allow_credentials: bool = True
    cors_allow_methods: List[str] = ["*"]
    cors_allow_headers: List[str] = ["*"]


settings = Settings()


