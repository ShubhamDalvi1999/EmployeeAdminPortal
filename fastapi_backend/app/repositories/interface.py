from __future__ import annotations

from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from ..schemas.employee import Employee, EmployeeIn, EmployeeArchived


class AbstractEmployeeRepository(ABC):
    @abstractmethod
    def list_all(self) -> List[Employee]:
        raise NotImplementedError

    @abstractmethod
    def get_by_id(self, employee_id: str) -> Optional[Employee]:
        raise NotImplementedError

    @abstractmethod
    def add(self, payload: EmployeeIn) -> Employee:
        raise NotImplementedError

    @abstractmethod
    def replace(self, employee_id: str, payload: EmployeeIn) -> Employee:
        raise NotImplementedError

    @abstractmethod
    def update_fields(self, employee_id: str, fields: Dict[str, Any]) -> Employee:
        raise NotImplementedError

    @abstractmethod
    def delete(self, employee_id: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def list_archived(self) -> List[EmployeeArchived]:
        raise NotImplementedError


