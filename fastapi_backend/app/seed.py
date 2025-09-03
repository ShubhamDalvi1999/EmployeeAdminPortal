from __future__ import annotations

from typing import Sequence
from .schemas.employee import EmployeeIn
from .repositories.interface import AbstractEmployeeRepository


DEFAULT_EMPLOYEES: Sequence[EmployeeIn] = (
    EmployeeIn(name="Alice Johnson", email="alice@example.com", phone="1234567890", salary=85000),
    EmployeeIn(name="Bob Smith", email="bob@example.com", phone="9876543210", salary=92000),
    EmployeeIn(name="Charlie Chen", email=None, phone=None, salary=78000),
)


def seed_if_empty(repo: AbstractEmployeeRepository) -> int:
    existing = repo.list_all()
    if existing:
        return 0
    count = 0
    for e in DEFAULT_EMPLOYEES:
        try:
            repo.add(e)
            count += 1
        except Exception:
            # Ignore duplicates or transient errors during seed
            pass
    return count


