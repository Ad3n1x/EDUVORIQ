"""Database connection helpers for EDUVORIQ (MariaDB/MySQL)."""
import os
from contextlib import contextmanager

import mysql.connector
from mysql.connector import Error


def connect():
    """Return a fresh connection; credentials can be overridden with env vars."""
    return mysql.connector.connect(
        host=os.getenv("EDUVORIQ_DB_HOST", "localhost"),
        port=int(os.getenv("EDUVORIQ_DB_PORT", "3306")),
        user=os.getenv("EDUVORIQ_DB_USER", "root"),
        password=os.getenv("EDUVORIQ_DB_PASSWORD", ""),
        database=os.getenv("EDUVORIQ_DB_NAME", "hybrid_db"),
        autocommit=False,
        charset="utf8mb4",
        collation="utf8mb4_unicode_ci",
    )


def get_cursor(connection=None, dictionary=True):
    """Create a cursor and reconnect a dropped connection when possible."""
    db = connection or connect()
    if not db.is_connected():
        db.reconnect(attempts=3, delay=1)
    return db.cursor(dictionary=dictionary)


@contextmanager
def transaction(connection=None):
    """Commit on success and roll back on failure."""
    db = connection or connect()
    owned = connection is None
    try:
        if not db.is_connected():
            db.reconnect(attempts=3, delay=1)
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        if owned and db.is_connected():
            db.close()


def database_available():
    """Return a simple health-check result without leaking credentials."""
    try:
        db = connect()
        cursor = db.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()
        cursor.close()
        db.close()
        return True
    except Error:
        return False
