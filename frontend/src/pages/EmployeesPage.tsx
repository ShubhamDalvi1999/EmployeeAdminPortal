'use client';

import React, { useMemo, useState } from 'react';
import { useEmployees } from '../hooks/useEmployees';
import type { Employee, NewEmployee } from '../types/Employee';
import { EmployeeForm } from '../components/EmployeeForm';
import { EmployeeList } from '../components/EmployeeList';
import { api } from '../api/client';

export const EmployeesPage: React.FC = () => {
  const { employees, loading, error, add, update, patch, remove } = useEmployees();
  const [editing, setEditing] = useState<Employee | null>(null);
  const [busy, setBusy] = useState(false);
  const [archived, setArchived] = useState<Employee[]>([]);
  const [showArchived, setShowArchived] = useState(false);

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

  async function loadArchived() {
    try {
      const data = await api.get<Array<Employee & { deleted_at: string }>>('/api/Employees/archived');
      setArchived(data as unknown as Employee[]);
    } catch {
      setArchived([]);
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

  async function handleRename(id: string, newName: string) {
    await patch(id, [{ op: 'replace', path: '/name', value: newName }]);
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
      <div className="panel" style={{ display: 'flex', alignItems: 'center', gap: 12 }}>
        <label style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
          <input type="checkbox" checked={showArchived} onChange={e => { setShowArchived(e.target.checked); if (e.target.checked) void loadArchived(); }} />
          Show archived employees
        </label>
        {showArchived && <button className="btn-secondary" onClick={() => void loadArchived()}>Refresh</button>}
      </div>
      {loading ? (
        <div className="panel">Loading employees…</div>
      ) : (
        <EmployeeList items={employees} busy={busy} onEdit={setEditing} onDelete={handleDelete} onRename={handleRename} />
      )}
      {showArchived && (
        <div className="panel">
          <h3>Archived</h3>
          {archived.length === 0 ? <div>No archived employees.</div> : (
            <ul>
              {archived.map(a => (
                <li key={a.id}>{a.name} ({a.email ?? 'no email'})</li>
              ))}
            </ul>
          )}
        </div>
      )}
    </div>
  );
};


