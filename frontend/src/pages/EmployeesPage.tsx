'use client';

import React, { useMemo, useState } from 'react';
import { useEmployees } from '../hooks/useEmployees';
import type { Employee, NewEmployee } from '../types/Employee';
import { EmployeeForm } from '../components/EmployeeForm';
import { EmployeeList } from '../components/EmployeeList';

export const EmployeesPage: React.FC = () => {
  const { employees, loading, error, add, update, patch, remove } = useEmployees();
  const [editing, setEditing] = useState<Employee | null>(null);
  const [busy, setBusy] = useState(false);

  const title = useMemo(() => (editing ? 'Update' : 'Add'), [editing]);

  async function handleSubmit(data: NewEmployee) {
    setBusy(true);
    try {
      if (editing) {
        await update(editing.id, data);
        setEditing(null);
      } else {
        await add(data);
      }
    } finally {
      setBusy(false);
    }
  }

  async function handleDelete(emp: Employee) {
    const ok = window.confirm(`Delete employee ${emp.name}?`);
    if (!ok) return;
    setBusy(true);
    try {
      await remove(emp.id);
    } finally {
      setBusy(false);
    }
  }

  async function handleQuickRename(emp: Employee) {
    const name = window.prompt('New name', emp.name);
    if (!name || name.trim() === emp.name) return;
    await patch(emp.id, [{ op: 'replace', path: '/name', value: name.trim() }]);
  }

  return (
    <div className="grid" style={{ display: 'grid', gap: 16, gridTemplateColumns: '1fr' }}>
      <EmployeeForm
        initial={editing}
        onSubmit={handleSubmit}
        onCancel={() => setEditing(null)}
        submitLabel={`${title} Employee`}
        busy={busy}
      />

      {error && <div className="panel error" role="alert">{error}</div>}
      {loading ? (
        <div className="panel">Loading employees…</div>
      ) : (
        <EmployeeList items={employees} busy={busy} onEdit={setEditing} onDelete={handleDelete} onQuickRename={handleQuickRename} />
      )}
    </div>
  );
};


