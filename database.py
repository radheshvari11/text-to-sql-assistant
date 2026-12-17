"""Connects to the SQLite database and runs queries (read-only)."""
import sqlite3

import pandas as pd

DB_PATH = "ecommerce.db"


def get_connection():
    # mode=ro opens the database read-only, so nothing can be changed
    return sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)


def get_schema() -> str:
    """Returns tables and columns as text, to give Gemini context."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
    lines = []
    for (table,) in cur.fetchall():
        cur.execute(f'PRAGMA table_info("{table}")')
        cols = ", ".join(f"{c[1]} ({c[2]})" for c in cur.fetchall())
        lines.append(f"Table {table}: {cols}")
    conn.close()
    return "\n".join(lines)


def run_query(sql: str) -> pd.DataFrame:
    conn = get_connection()
    try:
        return pd.read_sql_query(sql, conn)
    finally:
        conn.close()
