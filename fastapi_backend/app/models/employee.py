from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, DateTime
from datetime import datetime
from ..db import Base


class EmployeeORM(Base):
    __tablename__ = "Employees"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(256))
    email: Mapped[str | None] = mapped_column(String(256), index=True)
    phone: Mapped[str | None] = mapped_column(String(32))
    salary: Mapped[float]


class EmployeeDeletedORM(Base):
    __tablename__ = "Employees_Deleted"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(256))
    email: Mapped[str | None] = mapped_column(String(256))
    phone: Mapped[str | None] = mapped_column(String(32))
    salary: Mapped[float]
    deleted_at: Mapped[datetime] = mapped_column(DateTime(timezone=False))


