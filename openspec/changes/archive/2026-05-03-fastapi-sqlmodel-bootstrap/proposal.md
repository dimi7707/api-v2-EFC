## Why

The English Flash Card v2 project needs a greenfield REST API built on modern Python tooling. The existing codebase has no API layer yet — this change bootstraps the full FastAPI application with proper project structure, database layer, and all planned endpoints as stubs ready for incremental implementation.

## What Changes

- Initialize a FastAPI project managed by `uv` (Python 3.14)
- Integrate SQLModel as the ORM, mapping all 6 DB tables from `db/initial-schema.sql`
- Provide database CLI commands: create/drop DB, run migrations, seed wordbank data
- Expose 18 REST endpoints across 6 domains — all returning stub JSON responses for now
- Containerize the application with a `Dockerfile` and `docker-compose.yml`
- Add a unit test suite covering all endpoints (stub responses)
- Apply implementation-quality standards throughout (SRP, no magic constants, DRY, typed)

## Capabilities

### New Capabilities

- `project-setup`: FastAPI project scaffolding with uv, Python 3.14, Pydantic, SQLModel, Docker
- `database-layer`: SQLModel models for all 6 tables, Alembic migrations, seed scripts, DB CLI commands
- `auth-endpoints`: POST /auth/signup, POST /auth/login, POST /auth/logout, GET /auth/me
- `session-endpoints`: GET /sessions/next, POST /sessions, POST /sessions/{id}/activity, GET /sessions/{id}/results
- `user-progress-endpoints`: GET /user/progress, GET /user/stats, GET /user/cohorts
- `wordbank-endpoints`: GET /wordbank, GET /wordbank/{id}
- `admin-endpoints`: POST /admin/approve-user/{user_id}, POST /admin/wordbank/seed, GET /admin/users
- `exercises-endpoints`: POST /exercises/generate

### Modified Capabilities

## Impact

- Creates entire `src/` application tree (no existing code is modified)
- New dependencies: `fastapi`, `sqlmodel`, `alembic`, `psycopg2-binary`, `python-jose`, `passlib`, `uvicorn`
- New dev dependencies: `pytest`, `httpx`, `pytest-asyncio`
- New files: `Dockerfile`, `docker-compose.yml`, `pyproject.toml`, `.env.example`
- Database: PostgreSQL (via Docker Compose); schema driven by SQLModel models + Alembic
