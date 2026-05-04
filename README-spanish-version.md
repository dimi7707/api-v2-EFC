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

## Estructura del proyecto

```
src/app/
├── main.py          # App factory, routers, CORS
├── config.py        # Settings via pydantic-settings
├── database.py      # Engine + get_session dependency
├── models/          # SQLModel table models (User, Wordbank, UserWord, LearningSession, Activity, UserProgress)
├── routers/         # FastAPI routers por dominio (auth, sessions, user, wordbank, admin, exercises)
├── schemas/         # Pydantic request/response schemas
└── cli/
    └── db.py        # CLI de base de datos (efc-db)

alembic/             # Migraciones
tests/               # Suite de tests
```

## Endpoints

| Dominio | Método | Ruta |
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

> Todos los endpoints devuelven stubs por ahora. La implementación real se añade incrementalmente.

## Puesta en marcha

### Con Docker (recomendado)

```bash
cp .env.example .env
docker compose up --build
```

API disponible en `http://localhost:8000` · Docs en `http://localhost:8000/docs`

### Local

Requiere PostgreSQL corriendo y `uv` instalado (`curl -LsSf https://astral.sh/uv/install.sh | sh`).

```bash
cp .env.example .env
# Editar DATABASE_URL en .env con tu conexión local

uv sync
uv run uvicorn app.main:app --reload
```

## Base de datos

El CLI `efc-db` gestiona la base de datos:

```bash
uv run efc-db migrate   # Corre las migraciones (Alembic upgrade head)
uv run efc-db create    # Crea todas las tablas directamente
uv run efc-db seed      # Llena el wordbank con datos iniciales
uv run efc-db drop      # Elimina todas las tablas
```

## Tests

```bash
uv run pytest           # Corre los 17 tests (no requiere DB para los stubs)
uv run pytest -v        # Con detalle por test
```

## Variables de entorno

| Variable | Descripción | Default |
|---|---|---|
| `DATABASE_URL` | Conexión PostgreSQL | `postgresql://efc:efc@localhost:5432/efc` |
| `SECRET_KEY` | Clave para firmar JWT | `change-me-in-production` |
| `APP_ENV` | Entorno (`development`/`production`) | `development` |
