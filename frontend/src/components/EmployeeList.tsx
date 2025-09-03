'use client';

import React from 'react';
import type { Employee } from '../types/Employee';

interface Props {
  items: Employee[];
  busy?: boolean;
  onEdit: (employee: Employee) => void;
  onDelete: (employee: Employee) => void;
  onQuickRename?: (employee: Employee) => void;
}

export const EmployeeList: React.FC<Props> = ({ items, busy = false, onEdit, onDelete, onQuickRename }) => {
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
              <td>{emp.name}</td>
              <td>{emp.email}</td>
              <td>{emp.phone}</td>
              <td>${emp.salary.toLocaleString()}</td>
              <td>
                <div className="toolbar">
                  <button className="btn-secondary" onClick={() => onEdit(emp)} disabled={busy}>Edit</button>
                  {onQuickRename && (
                    <button className="btn-secondary" onClick={() => onQuickRename(emp)} disabled={busy}>Rename</button>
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


