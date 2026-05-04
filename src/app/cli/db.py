import subprocess

import typer
from sqlmodel import SQLModel, Session

from app.database import engine

cli = typer.Typer(help="EFC database management commands")


@cli.command()
def create() -> None:
    """Create all database tables."""
    import app.models  # noqa: F401
    SQLModel.metadata.create_all(engine)
    typer.echo("All tables created.")


@cli.command()
def drop() -> None:
    """Drop all database tables."""
    import app.models  # noqa: F401
    confirmed = typer.confirm("This will drop ALL tables. Continue?")
    if not confirmed:
        raise typer.Abort()
    SQLModel.metadata.drop_all(engine)
    typer.echo("All tables dropped.")


@cli.command()
def migrate() -> None:
    """Run Alembic migrations (upgrade head)."""
    result = subprocess.run(["alembic", "upgrade", "head"], capture_output=True, text=True)
    typer.echo(result.stdout)
    if result.returncode != 0:
        typer.echo(result.stderr, err=True)
        raise typer.Exit(code=result.returncode)


@cli.command()
def seed() -> None:
    """Seed the wordbank table with sample data."""
    from app.models.wordbank import Wordbank

    sample_words = [
        Wordbank(english_word="hello", spanish_translations=["hola"], note="Basic greeting"),
        Wordbank(english_word="world", spanish_translations=["mundo"]),
        Wordbank(english_word="house", spanish_translations=["casa", "hogar"]),
        Wordbank(english_word="water", spanish_translations=["agua"]),
        Wordbank(english_word="time", spanish_translations=["tiempo", "hora", "vez"]),
    ]

    with Session(engine) as session:
        from sqlmodel import select
        inserted = 0
        for word in sample_words:
            already = session.exec(select(Wordbank).where(Wordbank.english_word == word.english_word)).first()
            if not already:
                session.add(word)
                inserted += 1
        session.commit()

    typer.echo(f"Seeded {inserted} new words into wordbank.")
    typer.echo("To extend to 1000 words: add entries to the sample_words list or load from a JSON/CSV file.")
