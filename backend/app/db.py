import os

import psycopg

DATABASE_URL = os.getenv("DATABASE_URL", "")


def is_db_up():
    try:
        with psycopg.connect(DATABASE_URL, connect_timeout=2) as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.Error:
        return False