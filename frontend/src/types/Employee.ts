export interface Employee {
  id: string;
  name: string;
  email: string;
  phone: string;
  salary: number;
}

export type NewEmployee = Omit<Employee, 'id'>;


