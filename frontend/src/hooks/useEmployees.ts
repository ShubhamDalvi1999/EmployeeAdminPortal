import { useCallback, useEffect, useMemo, useState } from 'react';
import { api } from '../api/client';
import type { Employee, NewEmployee } from '../types/Employee';

interface UseEmployeesResult {
  employees: Employee[];
  loading: boolean;
  error: string | null;
  refresh: () => void;
  add: (data: NewEmployee) => Promise<Employee | null>;
  update: (id: string, data: NewEmployee) => Promise<Employee | null>;
  patch: (id: string, ops: Array<{ op: 'replace'|'add'|'remove'; path: string; value?: unknown }>) => Promise<Employee | null>;
  remove: (id: string) => Promise<boolean>;
}

export function useEmployees(): UseEmployeesResult {
  const [employees, setEmployees] = useState<Employee[]>([]);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.get<Employee[]>('/api/Employees');
      setEmployees(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to load employees');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void load();
  }, [load]);

  const add = useCallback(async (data: NewEmployee) => {
    try {
      const created = await api.post<Employee, NewEmployee>('/api/Employees', data);
      setEmployees(prev => [created, ...prev]);
      return created;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to add employee');
      return null;
    }
  }, []);

  const update = useCallback(async (id: string, data: NewEmployee) => {
    try {
      const updated = await api.put<Employee, NewEmployee>(`/api/Employees/${id}`, data);
      setEmployees(prev => prev.map(e => e.id === id ? updated : e));
      return updated;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update employee');
      return null;
    }
  }, []);

  const patch = useCallback(async (id: string, ops: Array<{ op: 'replace'|'add'|'remove'; path: string; value?: unknown }>) => {
    try {
      const updated = await api.patch<Employee, typeof ops>(`/api/Employees/${id}`, ops);
      setEmployees(prev => prev.map(e => e.id === id ? updated : e));
      return updated;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to patch employee');
      return null;
    }
  }, []);

  const remove = useCallback(async (id: string) => {
    try {
      await api.delete<void>(`/api/Employees/${id}`);
      setEmployees(prev => prev.filter(e => e.id !== id));
      return true;
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to delete employee');
      return false;
    }
  }, []);

  const refresh = useMemo(() => load, [load]);

  return { employees, loading, error, refresh, add, update, patch, remove };
}


