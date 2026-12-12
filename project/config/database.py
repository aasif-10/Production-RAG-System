from config.settings import get_settings
import psycopg
from psycopg.rows import dict_row


def connection():
    url = get_settings().database_url

    if not url:
        raise RuntimeError("DATABASE_URL is missing from .env")

    with psycopg.connect(url, row_factory=dict_row, connect_timeout=10) as conn:
        yield conn
