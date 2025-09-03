from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, func
from ..db import get_db
from ..models.employee import EmployeeORM
from ..schemas.employee import Employee, EmployeeIn


router = APIRouter(prefix="/api/Employees", tags=["Employees"])


@router.get("", response_model=list[Employee])
def get_all_employees(db: Session = Depends(get_db)):
    employees = db.execute(select(EmployeeORM)).scalars().all()
    return [Employee(id=e.id, name=e.name, email=e.email, phone=e.phone, salary=e.salary) for e in employees]


@router.get("/{id}", response_model=Employee)
def get_employee_by_id(id: str, db: Session = Depends(get_db)):
    employee = db.get(EmployeeORM, id)
    if not employee:
        raise HTTPException(status_code=404)
    return Employee(id=employee.id, name=employee.name, email=employee.email, phone=employee.phone, salary=employee.salary)


@router.post("", response_model=Employee, status_code=201)
def add_employee(payload: EmployeeIn, db: Session = Depends(get_db)):
    if payload.email:
        exists = db.execute(select(func.count()).select_from(EmployeeORM).where(EmployeeORM.email == payload.email)).scalar_one()
        if exists:
            raise HTTPException(status_code=400, detail={"errors": {"Email": ["An employee with this email already exists."]}})

    from uuid import uuid4
    new_id = str(uuid4())
    entity = EmployeeORM(id=new_id, name=payload.name, email=payload.email, phone=payload.phone, salary=payload.salary)
    db.add(entity)
    db.commit()
    db.refresh(entity)
    return Employee(id=entity.id, name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)


@router.put("/{id}", response_model=Employee)
def update_employee(id: str, payload: EmployeeIn, db: Session = Depends(get_db)):
    entity = db.get(EmployeeORM, id)
    if not entity:
        raise HTTPException(status_code=404)
    entity.name = payload.name
    entity.email = payload.email
    entity.phone = payload.phone
    entity.salary = payload.salary

    if payload.email:
        exists = db.execute(select(func.count()).select_from(EmployeeORM).where(EmployeeORM.email == payload.email, EmployeeORM.id != id)).scalar_one()
        if exists:
            raise HTTPException(status_code=400, detail={"errors": {"Email": ["An employee with this email already exists."]}})

    db.commit()
    db.refresh(entity)
    return Employee(id=entity.id, name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)


@router.patch("/{id}", response_model=Employee)
def patch_employee(id: str, ops: list[dict], db: Session = Depends(get_db)):
    entity = db.get(EmployeeORM, id)
    if not entity:
        raise HTTPException(status_code=404)

    for op in ops:
        operation = op.get("op")
        path = op.get("path", "").lstrip("/")
        value = op.get("value")
        if operation in ("replace", "add") and path in {"name", "email", "phone", "salary"}:
            setattr(entity, path, value)
        elif operation == "remove" and path in {"email", "phone"}:
            setattr(entity, path, None)

    # Validate by round-tripping via schema
    EmployeeIn(name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)

    if entity.email:
        exists = db.execute(select(func.count()).select_from(EmployeeORM).where(EmployeeORM.email == entity.email, EmployeeORM.id != id)).scalar_one()
        if exists:
            raise HTTPException(status_code=400, detail={"errors": {"Email": ["An employee with this email already exists."]}})

    db.commit()
    db.refresh(entity)
    return Employee(id=entity.id, name=entity.name, email=entity.email, phone=entity.phone, salary=entity.salary)


@router.delete("/{id}", status_code=204)
def delete_employee(id: str, db: Session = Depends(get_db)):
    entity = db.get(EmployeeORM, id)
    if not entity:
        raise HTTPException(status_code=404)
    db.delete(entity)
    db.commit()
    return None


