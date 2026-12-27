"""A very small database helper that works with SQLite (one file, for laptops) and PostgreSQL (a real server)."""
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from . import settings

POSTGRES = settings.DATABASE_URL.startswith("postgres")
MIGRATIONS = Path(__file__).resolve().parents[2] / "db" / "migrations"


@contextmanager
def connect():
    """Open a connection, save the work if all went well, undo it if something failed."""
    if POSTGRES:
        import psycopg
        conn = psycopg.connect(settings.DATABASE_URL, connect_timeout=5)
    else:
        conn = sqlite3.connect(settings.DATABASE_URL.removeprefix("sqlite:///"), timeout=10)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def run(conn, sql: str, params: tuple = ()):
    """Run one SQL statement. The code is written with ?, PostgreSQL wants %s."""
    return conn.execute(sql.replace("?", "%s") if POSTGRES else sql, params)


def rows(cursor) -> list[dict]:
    names = [column[0] for column in cursor.description]
    return [dict(zip(names, row)) for row in cursor.fetchall()]


def migrate(folder: Path = MIGRATIONS) -> list[str]:
    """Apply every migration file that this database has not seen yet, in number order."""
    applied = []
    with connect() as conn:
        if POSTGRES:                                    # several copies of the app may start at the same moment: one at a time
            run(conn, "SELECT pg_advisory_xact_lock(429)")
        run(conn, "CREATE TABLE IF NOT EXISTS schema_migrations (name TEXT PRIMARY KEY)")
        done = {row["name"] for row in rows(run(conn, "SELECT name FROM schema_migrations"))}
        for file in sorted(folder.glob("*.sql")):
            if file.name in done:
                continue
            for statement in file.read_text().split(";"):
                if statement.strip():
                    run(conn, statement)
            run(conn, "INSERT INTO schema_migrations (name) VALUES (?)", (file.name,))
            applied.append(file.name)
    return applied
