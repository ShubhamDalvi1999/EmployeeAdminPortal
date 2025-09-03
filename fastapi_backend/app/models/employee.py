from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String
from ..db import Base


class EmployeeORM(Base):
    __tablename__ = "Employees"
    id: Mapped[str] = mapped_column(String(36), primary_key=True)
    name: Mapped[str] = mapped_column(String(256))
    email: Mapped[str | None] = mapped_column(String(256), index=True)
    phone: Mapped[str | None] = mapped_column(String(32))
    salary: Mapped[float]


