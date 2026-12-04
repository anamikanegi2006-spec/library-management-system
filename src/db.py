"""Database helper functions using built-in SQLite (no MySQL Server or Workbench required)."""
import os
import sqlite3
from contextlib import contextmanager

from config import DB_CONFIG


def _ensure_initialized(conn):
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='book'")
    if cur.fetchone() is None:
        schema_path = DB_CONFIG["schema_path"]
        if os.path.exists(schema_path):
            with open(schema_path, "r", encoding="utf-8") as fp:
                conn.executescript(fp.read())
            conn.commit()


def _adapt_sql(sql):
    """Convert MySQL-style %s parameter placeholders to SQLite ? placeholders."""
    out = []
    i = 0
    in_single = False
    in_double = False
    n = len(sql)
    while i < n:
        ch = sql[i]
        if ch == "'" and not in_double:
            if in_single and i + 1 < n and sql[i + 1] == "'":
                out.append("''")
                i += 2
                continue
            in_single = not in_single
            out.append(ch)
            i += 1
        elif ch == '"' and not in_single:
            in_double = not in_double
            out.append(ch)
            i += 1
        elif not in_single and not in_double and ch == "%" and i + 1 < n and sql[i + 1] == "s":
            out.append("?")
            i += 2
        else:
            out.append(ch)
            i += 1
    return "".join(out)


class _AdaptedCursor:
    def __init__(self, cursor):
        self._cursor = cursor

    def execute(self, sql, params=()):
        return self._cursor.execute(_adapt_sql(sql), params)

    def executemany(self, sql, seq_of_params):
        return self._cursor.executemany(_adapt_sql(sql), seq_of_params)

    @property
    def rowcount(self):
        return self._cursor.rowcount

    @property
    def lastrowid(self):
        return self._cursor.lastrowid

    def fetchone(self):
        return self._cursor.fetchone()

    def fetchall(self):
        return self._cursor.fetchall()


def get_connection():
    """Open a connection to the local SQLite database file."""
    db_path = DB_CONFIG["db_path"]
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    _ensure_initialized(conn)
    return conn


def fetch_all(sql, params=()):
    """Run a SELECT query and return all rows as a list of dictionaries."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(_adapt_sql(sql), params)
        return [dict(row) for row in cur.fetchall()]
    finally:
        conn.close()


def fetch_one(sql, params=()):
    """Run a SELECT query and return the first row, or None."""
    rows = fetch_all(sql, params)
    return rows[0] if rows else None


def execute(sql, params=()):
    """Run an INSERT, UPDATE or DELETE and return the last inserted row id."""
    conn = get_connection()
    try:
        cur = conn.cursor()
        cur.execute(_adapt_sql(sql), params)
        conn.commit()
        return cur.lastrowid
    finally:
        conn.close()


@contextmanager
def transaction():
    """Group several statements so that they succeed or fail together."""
    conn = get_connection()
    try:
        cur = _AdaptedCursor(conn.cursor())
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
