## FastAPI backend (alternative to ASP.NET Core)

This folder provides a FastAPI implementation mirroring the C# API endpoints so the shared Next.js frontend can target either backend by switching the base URL.

### Structure

```
fastapi_backend/
  app/
    api/
      employees.py        # Routers/handlers
    core/
      config.py           # Settings (DB URL, CORS)
    models/
      employee.py         # SQLAlchemy model
    schemas/
      employee.py         # Pydantic schemas
    db.py                 # Engine, session, Base
    main_app.py           # App factory and router wiring
  main.py                 # Uvicorn entrypoint (imports app)
  requirements.txt
```

### Endpoints

- GET `/api/Employees`
- GET `/api/Employees/{id}`
- POST `/api/Employees`
- PUT `/api/Employees/{id}`
- PATCH `/api/Employees/{id}` (JSON Patch-like ops)
- DELETE `/api/Employees/{id}`

### Run locally

1. Create a virtual environment and install dependencies:
```bash
python -m venv .venv
. .venv/Scripts/activate  # on Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
2. Start the dev server:
```bash
uvicorn main:app --reload --port 7011
```
3. Swagger UI: `http://localhost:7011/docs`

Configure the frontend to point at this backend:
```bash
cd ../frontend
echo NEXT_PUBLIC_API_BASE_URL=http://localhost:7011 > .env.local
npm run dev
```

### Database configuration

- Defaults to SQLite at `sqlite:///./employees.db` for quick start.
- Override via environment or `.env` file placed in `fastapi_backend/`:

```
# .env
FASTAPI_DATABASE_URL=sqlite:///./employees.db
# Example for SQL Server (requires driver and sqlalchemy[pyodbc]):
# FASTAPI_DATABASE_URL=mssql+pyodbc://USER:PASSWORD@SERVER/EmployeeAdminPortal?driver=ODBC+Driver+17+for+SQL+Server
```

If you need SQL Server support, install extras:
```bash
pip install sqlalchemy[pyodbc] pyodbc
```


