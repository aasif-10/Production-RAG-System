import psycopg
from pathlib import Path
from psycopg.rows import dict_row
from app.core.settings import get_settings
from contextlib import contextmanager


@contextmanager
def connection():
    settings = get_settings()
    url = settings.database_url

    if not url:
        raise RuntimeError("DATABASE_URL is missing from .env")

    with psycopg.connect(url, row_factory=dict_row, connect_timeout=10) as conn:
        yield conn


def initialize_database():
    schema_path = Path(__file__).parent.parent / "infra" / "schema.sql"
    schema = schema_path.read_text(encoding="utf-8")

    with connection() as conn:
        conn.execute(schema)

    print("Database schema initialized successfully")
