from fastapi import APIRouter, Depends, HTTPException
from ..schemas.employee import Employee, EmployeeIn, EmployeeArchived
from ..repositories.interface import AbstractEmployeeRepository
from ..deps import get_employee_repository


router = APIRouter(prefix="/api/Employees", tags=["Employees"])


@router.get("", response_model=list[Employee])
def get_all_employees(repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    return repo.list_all()


@router.get("/archived", response_model=list[EmployeeArchived])
def list_archived(repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    return repo.list_archived()


@router.get("/{id}", response_model=Employee)
def get_employee_by_id(id: str, repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    employee = repo.get_by_id(id)
    if not employee:
        raise HTTPException(status_code=404)
    return employee


@router.post("", response_model=Employee, status_code=201)
def add_employee(payload: EmployeeIn, repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    try:
        return repo.add(payload)
    except ValueError as e:
        if str(e) == "EmailExists":
            raise HTTPException(status_code=400, detail={"errors": {"Email": ["An employee with this email already exists."]}})
        raise


@router.put("/{id}", response_model=Employee)
def update_employee(id: str, payload: EmployeeIn, repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    try:
        return repo.replace(id, payload)
    except KeyError:
        raise HTTPException(status_code=404)
    except ValueError as e:
        if str(e) == "EmailExists":
            raise HTTPException(status_code=400, detail={"errors": {"Email": ["An employee with this email already exists."]}})
        raise


@router.patch("/{id}", response_model=Employee)
def patch_employee(id: str, ops: list[dict], repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    # interpret ops into field changes
    fields: dict[str, object] = {}
    for op in ops:
        operation = op.get("op")
        path = op.get("path", "").lstrip("/")
        value = op.get("value")
        if operation in ("replace", "add") and path in {"name", "email", "phone", "salary"}:
            fields[path] = value
        elif operation == "remove" and path in {"email", "phone"}:
            fields[path] = None
    try:
        return repo.update_fields(id, fields)
    except KeyError:
        raise HTTPException(status_code=404)
    except ValueError as e:
        if str(e) == "EmailExists":
            raise HTTPException(status_code=400, detail={"errors": {"Email": ["An employee with this email already exists."]}})
        raise


@router.delete("/{id}", status_code=204)
def delete_employee(id: str, repo: AbstractEmployeeRepository = Depends(get_employee_repository)):
    try:
        repo.delete(id)
    except KeyError:
        raise HTTPException(status_code=404)
    return None



