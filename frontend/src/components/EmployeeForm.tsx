'use client';

import React, { useEffect, useMemo, useState } from 'react';
import type { Employee, NewEmployee } from '../types/Employee';

interface Props {
  initial?: Employee | null;
  onSubmit: (data: NewEmployee) => Promise<void>;
  onCancel?: () => void;
  submitLabel?: string;
  busy?: boolean;
}

const empty: NewEmployee = { name: '', email: '', phone: '', salary: 0 };

export const EmployeeForm: React.FC<Props> = ({ initial, onSubmit, onCancel, submitLabel = 'Save', busy = false }) => {
  const [values, setValues] = useState<NewEmployee>(empty);
  const [error, setError] = useState<string | null>(null);
  const phoneRegex = /^(?:\+?[1-9]\d{9,14}|00[1-9]\d{8,14}|\d{10,15})$/;

  useEffect(() => {
    if (initial) {
      const { id: _id, ...rest } = initial;
      const normalized: NewEmployee = {
        name: (rest.name ?? '').toString(),
        email: (rest.email ?? '').toString(),
        phone: (rest.phone ?? '').toString(),
        salary: Number(rest.salary ?? 0)
      };
      setValues(normalized);
    } else {
      setValues(empty);
    }
  }, [initial]);

  const canSubmit = useMemo(() => {
    const phone = (values.phone ?? '').trim();
    const name = (values.name ?? '').trim();
    const email = (values.email ?? '').trim();
    const validPhone = phone.length === 0 || phoneRegex.test(phone);
    return name.length > 1 && email.length > 3 && validPhone && !busy;
  }, [values, busy]);

  function handleChange<T extends keyof NewEmployee>(key: T, value: NewEmployee[T]) {
    setValues(v => ({ ...v, [key]: value }));
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    if (!canSubmit) return;
    try {
      await onSubmit({
        name: (values.name ?? '').trim(),
        email: (values.email ?? '').trim(),
        phone: (values.phone ?? '').trim(),
        salary: Number(values.salary) || 0
      });
      if (!initial) {
        setValues(empty);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to submit');
    }
  }

  return (
    <form onSubmit={handleSubmit} className="panel" aria-busy={busy}>
      <h2>{initial ? 'Edit Employee' : 'Add Employee'}</h2>
      <div className="row">
        <div>
          <label>Name</label>
          <input
            type="text"
            value={values.name}
            onChange={e => handleChange('name', e.target.value)}
            placeholder="Jane Doe"
            required
          />
        </div>
        <div>
          <label>Email</label>
          <input
            type="email"
            value={values.email}
            onChange={e => handleChange('email', e.target.value)}
            placeholder="jane@example.com"
            required
          />
        </div>
      </div>
      <div className="row">
        <div>
          <label>Phone</label>
          <input
            type="tel"
            value={values.phone ?? ''}
            onChange={e => handleChange('phone', e.target.value)}
            placeholder="555-0100"
          />
          {(values.phone ?? '') && !phoneRegex.test((values.phone ?? '').trim()) && (
            <div className="error" role="alert">Phone must be 10-15 digits, optionally starting with + or 00</div>
          )}
        </div>
        <div>
          <label>Salary</label>
          <input
            type="number"
            step="0.01"
            value={values.salary}
            onChange={e => handleChange('salary', Number(e.target.value))}
            placeholder="75000"
            min={0}
          />
        </div>
      </div>
      {error && <div className="error" role="alert">{error}</div>}
      <div className="toolbar" style={{ marginTop: 12 }}>
        <button type="submit" disabled={!canSubmit}>{submitLabel}</button>
        {onCancel && <button type="button" className="btn-secondary" onClick={onCancel}>Cancel</button>}
        <span className="spacer" />
        <span className="badge">API: {process.env.NEXT_PUBLIC_API_BASE_URL ?? 'https://localhost:7010'}</span>
      </div>
    </form>
  );
};


