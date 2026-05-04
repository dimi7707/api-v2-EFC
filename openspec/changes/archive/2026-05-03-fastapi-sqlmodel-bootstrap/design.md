## Context

This is a greenfield FastAPI project for the English Flash Card v2 application. There is no existing API code — only the database schema in `db/initial-schema.sql`. The project starts from zero and needs to be production-ready from the first commit: proper package management, ORM, containerization, and a test suite.

The stack is fixed by the user: FastAPI + SQLModel + uv + Python 3.14 + PostgreSQL + Docker.

## Goals / Non-Goals

**Goals:**
- Bootstrap a complete, runnable FastAPI project using uv
- Map all 6 DB tables as SQLModel models (typed, no raw SQL in app code)
- Provide Alembic migrations and a seed command for the 1000-word wordbank
- Expose all 18 endpoints as stub responses (no business logic yet)
- Full Docker Compose setup: app + Postgres, single `docker compose up` to run
- Unit tests for every stub endpoint (verify HTTP 200 + expected JSON shape)

**Non-Goals:**
- Business logic implementation (auth, session logic, AI exercise generation)
- Production secrets management (use `.env.example` pattern)
- Frontend or mobile clients

## Decisions

### D1: Project layout — `src/` layout with domain modules

**Decision:** Use `src/app/` as the root package, with sub-packages per domain:
```
src/
  app/
    main.py          # FastAPI app factory
    config.py        # Settings via pydantic-settings
    database.py      # Engine + session dependency
    models/          # SQLModel table models (one file per table)
    routers/         # FastAPI routers (one file per domain)
    schemas/         # Pydantic response/request schemas (separate from DB models)
    cli/             # Typer CLI for db commands
```

**Rationale:** Domain-grouped routers keep each endpoint's stub + future implementation collocated. Separating DB models from API schemas avoids leaking DB internals to API consumers.

**Alternatives considered:**
- Single `models.py` file — fails at scale as the app grows
- DDD-style per-domain packages — overkill for a stub phase

---

### D2: ORM strategy — SQLModel table models + Alembic autogenerate

**Decision:** Define all 6 tables as `SQLModel` classes with `table=True`. Use Alembic with `autogenerate` to produce migrations from the model state rather than writing raw SQL migrations.

**Rationale:** SQLModel unifies Pydantic validation and SQLAlchemy ORM in one class, eliminating the dual-model boilerplate common in FastAPI + SQLAlchemy setups. Alembic autogenerate catches model drift automatically.

**Alternatives considered:**
- Raw Alembic SQL migrations — fragile, duplicates schema definition
- Pure SQLAlchemy models + separate Pydantic schemas — more boilerplate, SQLModel already handles this

---

### D3: Stub response format

**Decision:** Every stub endpoint returns `{"message": "Pending to implement: <endpoint name>"}` with HTTP 200.

**Rationale:** Simple, uniform, easy to find-and-replace when implementing. Tests assert on the `message` key.

---

### D4: Dependency management — uv with `pyproject.toml`

**Decision:** `uv` manages the virtualenv and dependencies via `pyproject.toml`. No `requirements.txt`. Run commands via `uv run`.

**Rationale:** `uv` is significantly faster than pip/poetry, has a built-in lockfile (`uv.lock`), and supports Python version pinning via `.python-version`.

---

### D5: Database CLI — Typer commands registered in `pyproject.toml`

**Decision:** Implement DB management commands as a Typer CLI app, registered as a `[project.scripts]` entry point (`efc-db`):
- `efc-db create` — create all tables
- `efc-db drop` — drop all tables
- `efc-db migrate` — run Alembic upgrade head
- `efc-db seed` — insert wordbank seed data

**Rationale:** Single entry point, no shell scripts to maintain, discoverable via `--help`.

---

### D6: Docker setup — multi-stage Dockerfile + Compose with health checks

**Decision:** 
- `Dockerfile`: two stages — `builder` (installs deps with uv) and `runtime` (copies venv, no uv in prod image)
- `docker-compose.yml`: `app` service + `db` (postgres:16) service with a health check before app starts

**Rationale:** Multi-stage keeps the final image small (no uv binary). Health check prevents the app from starting before Postgres is ready.

## Risks / Trade-offs

- **Python 3.14 is pre-release (as of proposal date)** → Some packages may not have wheels yet. Mitigation: pin `python-requires = ">=3.13"` in pyproject.toml so uv can fall back if needed; test build in Docker early.
- **SQLModel autogenerate may miss JSONB columns** → PostgreSQL-specific types need explicit `Column(JSONB)` annotations. Mitigation: define model fields with `sa_column=Column(JSONB())` where needed.
- **Stub endpoints have no auth** → Fine for now, but document in each router that auth middleware must be added before going to production.
- **UUID primary keys with `gen_random_uuid()`** → SQLModel default must use `uuid.uuid4` on the Python side, not rely on DB default, to avoid round-trips. Mitigation: use `default_factory=uuid.uuid4` on model fields.
