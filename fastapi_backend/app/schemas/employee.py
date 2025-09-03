from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
from datetime import datetime


class EmployeeIn(BaseModel):
    name: str
    email: Optional[EmailStr] = None
    phone: Optional[str] = None
    salary: float

    @field_validator("phone")
    @classmethod
    def validate_phone(cls, v: Optional[str]):
        if v is None or v == "":
            return v
        import re
        pattern = r"^(?:\+?[1-9]\d{9,14}|00[1-9]\d{8,14}|\d{10,15})$"
        if not re.match(pattern, v):
            raise ValueError("Phone number must be 10-15 digits and may start with '+' or '00'.")
        return v


class Employee(EmployeeIn):
    id: str


class EmployeeArchived(Employee):
    deleted_at: datetime


