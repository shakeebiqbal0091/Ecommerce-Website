# Backend Phase 1

This folder contains the initial FastAPI foundation. It is intentionally not
the whole e-commerce system yet.

## Setup

From the repository root:

```powershell
uv venv backend\.venv --python 3.10
uv pip install --python backend\.venv\Scripts\python.exe -r backend\requirements.txt
```

Copy `.env.example` to `.env` and replace only local placeholder values when
needed. Never commit `.env` or real credentials. Use a unique local-only
PostgreSQL password for `POSTGRES_PASSWORD`.

## Run locally

```powershell
backend\.venv\Scripts\python -m uvicorn app.main:app --app-dir backend --reload
```

Open `http://127.0.0.1:8000/health`.

## Optional PostgreSQL

Docker Compose can start a local PostgreSQL container:

```powershell
docker compose -f backend/docker-compose.yml up -d postgres
```

Set a local `POSTGRES_PASSWORD` environment variable before starting it, for
example by loading it from PowerShell:

```powershell
$env:POSTGRES_PASSWORD = "replace-with-a-local-only-password"
```
Docker Desktop must be running. PostgreSQL is not required for FastAPI startup
or health-check tests.
