## Purpose

The database layer defines the SQLModel ORM models, Alembic migration setup, CLI management commands, and the FastAPI session dependency.

## Requirements

### Requirement: SQLModel models for all six database tables
The system SHALL define one SQLModel class per table — `User`, `Wordbank`, `UserWord`, `LearningSession`, `Activity`, `UserProgress` — each with `table=True`. All UUID primary keys SHALL use `default_factory=uuid.uuid4`. JSONB columns SHALL use `sa_column=Column(JSONB())` for PostgreSQL compatibility. All timestamp fields SHALL have `default_factory=datetime.utcnow`.

#### Scenario: Model reflects schema
- **WHEN** a developer inspects the `User` model
- **THEN** all fields from `db/initial-schema.sql` (email, name, password_hash, is_approved, current_cohort_id, timestamps) are present with correct types

#### Scenario: UUID generated on Python side
- **WHEN** a new model instance is created without providing an `id`
- **THEN** a UUID4 is assigned automatically by Python before any DB insert

---

### Requirement: Alembic migrations managed via autogenerate
The project SHALL include an `alembic/` directory configured to import SQLModel metadata. The initial migration SHALL be generated via `alembic revision --autogenerate`. Migrations SHALL be run via `efc-db migrate`.

#### Scenario: Initial migration creates all tables
- **WHEN** `efc-db migrate` is run against a fresh database
- **THEN** all six tables exist with correct columns and foreign keys

#### Scenario: Migration is idempotent
- **WHEN** `efc-db migrate` is run a second time on an already-migrated database
- **THEN** it completes without error and makes no changes

---

### Requirement: Database CLI commands via Typer
A CLI entry point `efc-db` SHALL be registered in `pyproject.toml` and support four subcommands: `create` (create all tables), `drop` (drop all tables), `migrate` (alembic upgrade head), `seed` (insert wordbank seed data).

#### Scenario: Create tables
- **WHEN** `efc-db create` is run against a fresh PostgreSQL database
- **THEN** all six tables are created and a success message is printed

#### Scenario: Drop tables
- **WHEN** `efc-db drop` is run
- **THEN** all tables are dropped and a confirmation is printed

#### Scenario: Seed wordbank
- **WHEN** `efc-db seed` is run
- **THEN** at least one wordbank row is inserted and a count is printed

---

### Requirement: Database session provided via FastAPI dependency
A `get_session` dependency function SHALL yield a `Session` and close it after the request. The engine SHALL be created once at startup from the `DATABASE_URL` setting.

#### Scenario: Session injected into route
- **WHEN** a router function declares `session: Session = Depends(get_session)`
- **THEN** a valid SQLModel session is available and closed after the response is sent
