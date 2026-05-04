# English Flash Card v2 — API

FastAPI REST backend for an English vocabulary learning app with spaced repetition sessions, progress tracking, and AI-generated exercises.

## Stack

| | |
|---|---|
| **Runtime** | Python 3.13 · [uv](https://docs.astral.sh/uv/) |
| **Framework** | FastAPI |
| **ORM** | SQLModel + SQLAlchemy |
| **Database** | PostgreSQL 16 |
| **Migrations** | Alembic |
| **Tests** | pytest · pytest-asyncio · httpx |
| **Containers** | Docker + Docker Compose |

## Project structure

```
src/app/
├── main.py          # App factory, routers, CORS
├── config.py        # Settings via pydantic-settings
├── database.py      # Engine + get_session dependency
├── models/          # SQLModel table models (User, Wordbank, UserWord, LearningSession, Activity, UserProgress)
├── routers/         # FastAPI routers per domain (auth, sessions, user, wordbank, admin, exercises)
├── schemas/         # Pydantic request/response schemas
└── cli/
    └── db.py        # Database CLI (efc-db)

alembic/             # Migrations
tests/               # Test suite
```

## Endpoints

| Domain | Method | Path |
|---|---|---|
| **Auth** | POST | `/auth/signup` |
| | POST | `/auth/login` |
| | POST | `/auth/logout` |
| | GET | `/auth/me` |
| **Sessions** | GET | `/sessions/next` |
| | POST | `/sessions` |
| | POST | `/sessions/{id}/activity` |
| | GET | `/sessions/{id}/results` |
| **User** | GET | `/user/progress` |
| | GET | `/user/stats` |
| | GET | `/user/cohorts` |
| **Wordbank** | GET | `/wordbank` |
| | GET | `/wordbank/{id}` |
| **Admin** | POST | `/admin/approve-user/{user_id}` |
| | POST | `/admin/wordbank/seed` |
| | GET | `/admin/users` |
| **Exercises** | POST | `/exercises/generate` |

> All endpoints currently return stubs. Real implementation is added incrementally.

## Getting started

### With Docker (recommended)

```bash
cp .env.example .env
docker compose up --build
```

API available at `http://localhost:8000` · Docs at `http://localhost:8000/docs`

### Local

Requires PostgreSQL running and `uv` installed (`curl -LsSf https://astral.sh/uv/install.sh | sh`).

```bash
cp .env.example .env
# Edit DATABASE_URL in .env with your local connection

uv sync
uv run uvicorn app.main:app --reload
```

## Database

The `efc-db` CLI manages the database:

```bash
uv run efc-db migrate   # Run migrations (Alembic upgrade head)
uv run efc-db create    # Create all tables directly
uv run efc-db seed      # Populate the wordbank with initial data
uv run efc-db drop      # Drop all tables
```

## Tests

```bash
uv run pytest           # Run all 17 tests (no DB required for stubs)
uv run pytest -v        # Verbose output per test
```

## Environment variables

| Variable | Description | Default |
|---|---|---|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://efc:efc@localhost:5432/efc` |
| `SECRET_KEY` | JWT signing key | `change-me-in-production` |
| `APP_ENV` | Environment (`development`/`production`) | `development` |
