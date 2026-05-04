## 1. Project Scaffolding

- [x] 1.1 Initialize uv project: `uv init`, set Python 3.14 in `.python-version`, configure `pyproject.toml` with project metadata
- [x] 1.2 Add runtime dependencies: `fastapi`, `uvicorn[standard]`, `sqlmodel`, `alembic`, `psycopg2-binary`, `python-jose[cryptography]`, `passlib[bcrypt]`, `pydantic-settings`, `typer`
- [x] 1.3 Add dev dependencies: `pytest`, `pytest-asyncio`, `httpx`
- [x] 1.4 Create `src/app/` package structure: `main.py`, `config.py`, `database.py`, and empty sub-packages `models/`, `routers/`, `schemas/`, `cli/`
- [x] 1.5 Implement `config.py` with `pydantic-settings` `Settings` class loading `DATABASE_URL`, `SECRET_KEY`, `APP_ENV` from environment
- [x] 1.6 Create `.env.example` with all required environment variables documented

## 2. Database Layer

- [x] 2.1 Implement `models/user.py` — `User` SQLModel table with all fields from schema (UUID PK with `default_factory=uuid.uuid4`, JSONB-compatible fields where needed)
- [x] 2.2 Implement `models/wordbank.py` — `Wordbank` SQLModel table with `spanish_translations` as `sa_column=Column(JSONB())`
- [x] 2.3 Implement `models/userword.py` — `UserWord` SQLModel table with FK references to `User` and `Wordbank`
- [x] 2.4 Implement `models/learning_session.py` — `LearningSession` SQLModel table with FK to `User`
- [x] 2.5 Implement `models/activity.py` — `Activity` SQLModel table with `exercise` as `sa_column=Column(JSONB())`, FKs to `LearningSession` and `Wordbank`
- [x] 2.6 Implement `models/user_progress.py` — `UserProgress` SQLModel table with unique FK to `User`
- [x] 2.7 Implement `database.py` — create engine from `Settings.database_url`, define `get_session` dependency
- [x] 2.8 Initialize Alembic: `alembic init alembic/`, configure `env.py` to import SQLModel metadata and use `Settings.database_url`
- [x] 2.9 Generate initial migration: `alembic revision --autogenerate -m "initial schema"`
- [x] 2.10 Implement `cli/db.py` Typer app with `create`, `drop`, `migrate`, `seed` commands
- [x] 2.11 Register `efc-db` entry point in `pyproject.toml` `[project.scripts]`
- [x] 2.12 Implement seed data for wordbank (at least sample entries; document how to extend to 1000 words)

## 3. API Routers — Stub Endpoints

- [x] 3.1 Implement `routers/auth.py` with 4 stub endpoints: `POST /auth/signup`, `POST /auth/login`, `POST /auth/logout`, `GET /auth/me`
- [x] 3.2 Implement `routers/sessions.py` with 4 stub endpoints: `GET /sessions/next`, `POST /sessions`, `POST /sessions/{id}/activity`, `GET /sessions/{id}/results`
- [x] 3.3 Implement `routers/user.py` with 3 stub endpoints: `GET /user/progress`, `GET /user/stats`, `GET /user/cohorts`
- [x] 3.4 Implement `routers/wordbank.py` with 2 stub endpoints: `GET /wordbank`, `GET /wordbank/{id}`
- [x] 3.5 Implement `routers/admin.py` with 3 stub endpoints: `POST /admin/approve-user/{user_id}`, `POST /admin/wordbank/seed`, `GET /admin/users`
- [x] 3.6 Implement `routers/exercises.py` with 1 stub endpoint: `POST /exercises/generate`
- [x] 3.7 Implement `main.py` FastAPI app factory — include all routers, configure CORS, add `/health` endpoint

## 4. Unit Tests

- [x] 4.1 Configure `pytest.ini` or `pyproject.toml` pytest settings with `asyncio_mode = "auto"`
- [x] 4.2 Create `tests/conftest.py` with `AsyncClient` fixture using `ASGITransport`
- [x] 4.3 Write tests for all 4 auth endpoints (assert HTTP 200 + message key)
- [x] 4.4 Write tests for all 4 session endpoints
- [x] 4.5 Write tests for all 3 user progress endpoints
- [x] 4.6 Write tests for all 2 wordbank endpoints
- [x] 4.7 Write tests for all 3 admin endpoints
- [x] 4.8 Write test for exercises generate endpoint
- [x] 4.9 Run `uv run pytest` and confirm all tests pass

## 5. Docker

- [x] 5.1 Write multi-stage `Dockerfile`: `builder` stage installs deps with uv into `/app/.venv`; `runtime` stage copies venv and app code, runs uvicorn
- [x] 5.2 Write `docker-compose.yml` with `app` and `db` (postgres:16) services; set `depends_on` with health check condition; map `.env` file
- [x] 5.3 Add `.dockerignore` to exclude `.venv`, `__pycache__`, `.env`, `*.pyc`
- [x] 5.4 Test `docker compose up` end-to-end — confirm API accessible and `/docs` loads
