from __future__ import annotations

from typing import List, Optional, Dict, Any
from pymongo.collection import Collection
from ..schemas.employee import Employee, EmployeeIn, EmployeeArchived
from .interface import AbstractEmployeeRepository


class MongoEmployeeRepository(AbstractEmployeeRepository):
    def __init__(self, collection: Collection):
        self.collection = collection

    def list_all(self) -> List[Employee]:
        docs = list(self.collection.find({}))
        return [Employee(id=str(d.get("_id")), name=d.get("name"), email=d.get("email"), phone=d.get("phone"), salary=float(d.get("salary", 0))) for d in docs]

    def get_by_id(self, employee_id: str) -> Optional[Employee]:
        doc = self.collection.find_one({"_id": employee_id})
        if not doc:
            return None
        return Employee(id=str(doc.get("_id")), name=doc.get("name"), email=doc.get("email"), phone=doc.get("phone"), salary=float(doc.get("salary", 0)))

    def add(self, payload: EmployeeIn) -> Employee:
        if payload.email:
            exists = self.collection.count_documents({"email": payload.email}, limit=1)
            if exists:
                raise ValueError("EmailExists")
        doc = {"_id": __import__("uuid").uuid4().hex, "name": payload.name, "email": payload.email, "phone": payload.phone, "salary": payload.salary}
        self.collection.insert_one(doc)
        return Employee(id=doc["_id"], name=doc["name"], email=doc.get("email"), phone=doc.get("phone"), salary=float(doc.get("salary", 0)))

    def replace(self, employee_id: str, payload: EmployeeIn) -> Employee:
        if payload.email:
            exists = self.collection.count_documents({"email": payload.email, "_id": {"$ne": employee_id}}, limit=1)
            if exists:
                raise ValueError("EmailExists")
        res = self.collection.find_one_and_update(
            {"_id": employee_id},
            {"$set": {"name": payload.name, "email": payload.email, "phone": payload.phone, "salary": payload.salary}},
            return_document=True,
        )
        if not res:
            raise KeyError("NotFound")
        return Employee(id=employee_id, name=res.get("name"), email=res.get("email"), phone=res.get("phone"), salary=float(res.get("salary", 0)))

    def update_fields(self, employee_id: str, fields: Dict[str, Any]) -> Employee:
        if "email" in fields and fields["email"]:
            exists = self.collection.count_documents({"email": fields["email"], "_id": {"$ne": employee_id}}, limit=1)
            if exists:
                raise ValueError("EmailExists")
        res = self.collection.find_one_and_update(
            {"_id": employee_id},
            {"$set": {k: v for k, v in fields.items() if k in {"name", "email", "phone", "salary"}}},
            return_document=True,
        )
        if not res:
            raise KeyError("NotFound")
        return Employee(id=employee_id, name=res.get("name"), email=res.get("email"), phone=res.get("phone"), salary=float(res.get("salary", 0)))

    def delete(self, employee_id: str) -> None:
        # Soft-delete: move doc to Employees_Deleted collection
        doc = self.collection.find_one({"_id": employee_id})
        if not doc:
            raise KeyError("NotFound")
        from datetime import datetime
        archive = self.collection.database["Employees_Deleted"]
        doc["deleted_at"] = datetime.utcnow().isoformat()
        archive.insert_one(doc)
        self.collection.delete_one({"_id": employee_id})

    def list_archived(self) -> List[EmployeeArchived]:
        archive = self.collection.database["Employees_Deleted"]
        docs = list(archive.find({}))
        def to_dt(val):
            from datetime import datetime
            if isinstance(val, str):
                try:
                    return datetime.fromisoformat(val)
                except Exception:
                    return datetime.utcnow()
            return val or datetime.utcnow()
        return [EmployeeArchived(id=str(d.get("_id")), name=d.get("name"), email=d.get("email"), phone=d.get("phone"), salary=float(d.get("salary", 0)), deleted_at=to_dt(d.get("deleted_at"))) for d in docs]


