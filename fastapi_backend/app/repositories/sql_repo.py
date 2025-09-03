from __future__ import annotations

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from ..schemas.employee import Employee, EmployeeIn
from ..models.employee import EmployeeORM
from .interface import AbstractEmployeeRepository


class SqlAlchemyEmployeeRepository(AbstractEmployeeRepository):
    def __init__(self, db: Session):
        self.db = db

    def list_all(self) -> List[Employee]:
        rows = self.db.execute(select(EmployeeORM)).scalars().all()
        return [Employee(id=r.id, name=r.name, email=r.email, phone=r.phone, salary=r.salary) for r in rows]

    def get_by_id(self, employee_id: str) -> Optional[Employee]:
        r = self.db.get(EmployeeORM, employee_id)
        if not r:
            return None
        return Employee(id=r.id, name=r.name, email=r.email, phone=r.phone, salary=r.salary)

    def add(self, payload: EmployeeIn) -> Employee:
        if payload.email:
            exists = self.db.execute(select(func.count()).select_from(EmployeeORM).where(EmployeeORM.email == payload.email)).scalar_one()
            if exists:
                raise ValueError("EmailExists")
        from uuid import uuid4
        entity = EmployeeORM(id=str(uuid4()), name=payload.name, email=payload.email, phone=payload.phone, salary=payload.salary)
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return Employee(id=entity.id, name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)

    def replace(self, employee_id: str, payload: EmployeeIn) -> Employee:
        entity = self.db.get(EmployeeORM, employee_id)
        if not entity:
            raise KeyError("NotFound")
        entity.name = payload.name
        entity.email = payload.email
        entity.phone = payload.phone
        entity.salary = payload.salary
        if payload.email:
            exists = self.db.execute(select(func.count()).select_from(EmployeeORM).where(EmployeeORM.email == payload.email, EmployeeORM.id != employee_id)).scalar_one()
            if exists:
                raise ValueError("EmailExists")
        self.db.commit()
        self.db.refresh(entity)
        return Employee(id=entity.id, name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)

    def update_fields(self, employee_id: str, fields: Dict[str, Any]) -> Employee:
        entity = self.db.get(EmployeeORM, employee_id)
        if not entity:
            raise KeyError("NotFound")
        for k, v in fields.items():
            if k in {"name", "email", "phone", "salary"}:
                setattr(entity, k, v)
        if entity.email:
            exists = self.db.execute(select(func.count()).select_from(EmployeeORM).where(EmployeeORM.email == entity.email, EmployeeORM.id != employee_id)).scalar_one()
            if exists:
                raise ValueError("EmailExists")
        self.db.commit()
        self.db.refresh(entity)
        return Employee(id=entity.id, name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)

    def delete(self, employee_id: str) -> None:
        entity = self.db.get(EmployeeORM, employee_id)
        if not entity:
            raise KeyError("NotFound")
        self.db.delete(entity)
        self.db.commit()


