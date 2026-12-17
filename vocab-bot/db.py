import sqlite3

DB_PATH = "vocab.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_tables():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id       INTEGER NOT NULL,
                word          TEXT    NOT NULL,
                translation   TEXT    NOT NULL,
                interval_days INTEGER NOT NULL DEFAULT 1,
                due_date      TEXT    NOT NULL DEFAULT (date('now'))
            )
        """)