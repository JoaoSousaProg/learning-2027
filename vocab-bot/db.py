import sqlite3

DB_PATH = "vocab.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def add_word(user_id, word, translation):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO words (user_id, word, translation) VALUES (?, ?, ?)",
            (user_id, word, translation),
        )

def get_words(user_id):
    with get_connection() as conn:
            return conn.execute(
                 "SELECT word,translation FROM words WHERE user_id = ?",
                 (user_id,),
            ).fetchall()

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