'use client';

import React, { useState } from 'react';
import type { Employee } from '../types/Employee';

interface Props {
  items: Employee[];
  busy?: boolean;
  onEdit: (employee: Employee) => void;
  onDelete: (employee: Employee) => void;
  onRename?: (id: string, newName: string) => Promise<void> | void;
}

export const EmployeeList: React.FC<Props> = ({ items, busy = false, onEdit, onDelete, onRename }) => {
  const [editingId, setEditingId] = useState<string | null>(null);
  const [tempName, setTempName] = useState<string>('');

  const startRename = (emp: Employee) => {
    if (busy) return;
    setEditingId(emp.id);
    setTempName(emp.name);
  };

  const cancelRename = () => {
    setEditingId(null);
    setTempName('');
  };

  const saveRename = async (emp: Employee) => {
    const newName = tempName.trim();
    if (!newName || newName === emp.name) {
      cancelRename();
      return;
    }
    try {
      await onRename?.(emp.id, newName);
    } finally {
      cancelRename();
    }
  };

  if (items.length === 0) {
    return <div className="panel">No employees yet.</div>;
  }

  return (
    <div className="panel">
      <table aria-busy={busy}>
        <thead>
          <tr>
            <th>Name</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Salary</th>
            <th style={{ width: 180 }}>Actions</th>
          </tr>
        </thead>
        <tbody>
          {items.map(emp => (
            <tr key={emp.id}>
              <td>
                {editingId === emp.id ? (
                  <div style={{ display: 'flex', gap: 8, alignItems: 'center' }}>
                    <input
                      type="text"
                      value={tempName}
                      onChange={e => setTempName(e.target.value)}
                      onKeyDown={e => {
                        if (e.key === 'Enter') void saveRename(emp);
                        if (e.key === 'Escape') cancelRename();
                      }}
                      autoFocus
                    />
                    <button className="btn-secondary" onClick={() => saveRename(emp)} disabled={busy || tempName.trim().length < 2}>Save</button>
                    <button className="btn-secondary" onClick={cancelRename} disabled={busy}>Cancel</button>
                  </div>
                ) : (
                  <span>{emp.name}</span>
                )}
              </td>
              <td>{emp.email}</td>
              <td>{emp.phone}</td>
              <td>${emp.salary.toLocaleString()}</td>
              <td>
                <div className="toolbar">
                  <button className="btn-secondary" onClick={() => onEdit(emp)} disabled={busy}>Edit</button>
                  {onRename && editingId !== emp.id && (
                    <button className="btn-secondary" onClick={() => startRename(emp)} disabled={busy}>Rename</button>
                  )}
                  <button className="btn-danger" onClick={() => onDelete(emp)} disabled={busy}>Delete</button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};


