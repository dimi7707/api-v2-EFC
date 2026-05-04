## Purpose

Project setup covers the toolchain, directory layout, containerization, and test infrastructure for the FastAPI application.

## Requirements

### Requirement: Project initialized with uv and Python 3.14
The system SHALL use `uv` as the sole package and virtualenv manager. A `pyproject.toml` SHALL declare all runtime and dev dependencies. A `.python-version` file SHALL pin Python to 3.14. A `uv.lock` lockfile SHALL be committed.

#### Scenario: Developer installs dependencies
- **WHEN** a developer runs `uv sync`
- **THEN** all runtime and dev dependencies are installed into a local `.venv` in under 30 seconds

#### Scenario: Application starts locally
- **WHEN** a developer runs `uv run uvicorn app.main:app --reload`
- **THEN** the FastAPI server starts and the OpenAPI docs are accessible at `/docs`

---

### Requirement: Application follows src layout with domain modules
The project SHALL follow the `src/app/` layout with sub-packages: `models/`, `routers/`, `schemas/`, `cli/`. A `config.py` module SHALL load all settings from environment variables via `pydantic-settings`.

#### Scenario: Settings loaded from environment
- **WHEN** the app boots with a `DATABASE_URL` env var set
- **THEN** `Settings.database_url` contains the value without hardcoding

---

### Requirement: Containerized with Dockerfile and docker-compose
A multi-stage `Dockerfile` SHALL produce a lean runtime image. A `docker-compose.yml` SHALL define an `app` service and a `db` (PostgreSQL 16) service. The `app` service SHALL not start until the `db` service passes its health check.

#### Scenario: Full stack starts with one command
- **WHEN** a developer runs `docker compose up`
- **THEN** both Postgres and the FastAPI app start, and the API is accessible on the mapped port

#### Scenario: App waits for database
- **WHEN** Postgres is still initializing
- **THEN** the app container waits until the db health check passes before starting

---

### Requirement: Unit test suite for all endpoints
A pytest suite SHALL cover every API endpoint. Tests SHALL use `httpx.AsyncClient` with `ASGITransport`. Dev dependencies SHALL include `pytest`, `pytest-asyncio`, and `httpx`.

#### Scenario: Tests pass with no external services
- **WHEN** `uv run pytest` is executed without a running database
- **THEN** all stub endpoint tests pass (no DB connection needed for stubs)
