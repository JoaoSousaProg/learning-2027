import sqlite3
from datetime import date, timedelta
from dotenv import load_dotenv
import os

load_dotenv()
DB_PATH = os.getenv("DB_PATH")


def get_connection():
    return sqlite3.connect(DB_PATH)


def add_word(user_id, word, translation):
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO words (user_id, word, translation) VALUES (?, ?, ?)",
                (user_id, word.strip().lower(), translation.strip().lower()),
            )
        return True
    except(sqlite3.IntegrityError):
         return False

def delete_word(user_id, word):
        with get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM words WHERE user_id = ? AND word = ?",
                (user_id, word.strip().lower()),
            )
            return cursor.rowcount

def get_words(user_id):
    with get_connection() as conn:
            rows = conn.execute(
                 "SELECT word,translation FROM words WHERE user_id = ?",
                 (user_id,),
            ).fetchall()
            return  [{"word": pair[0], "translation": pair[1]} for pair in rows]


def get_due_word(user_id):
     with get_connection() as conn:
            return conn.execute(
                 "SELECT id,word,translation,interval_days FROM words WHERE user_id = ? and due_date<=date('now') order by due_date asc limit 1" ,
                 (user_id,),
            ).fetchone()

def update_word(word_id, new_interval):
     with get_connection() as conn:
             return conn.execute(
                  "UPDATE words SET interval_days = ?, due_date=? WHERE id = ?",
                  (new_interval,(date.today()+timedelta(new_interval)).isoformat(),word_id)
             )  


def count_words(user_id):
     with get_connection() as conn:
             return conn.execute(
                  "SELECT COUNT(*) FROM words WHERE user_id = ?",
                  (user_id,)
             ).fetchone()[0]

def count_due_words(user_id):
     with get_connection() as conn:
             return conn.execute(
                  "SELECT COUNT(*) FROM words WHERE user_id = ? AND due_date<=date('now')",
                  (user_id,)
             ).fetchone()[0]

def get_user_ids():
     with get_connection() as conn:
             rows = conn.execute(
                  "SELECT DISTINCT user_id FROM words",
             ).fetchall()
             return  [pair[0] for pair in rows]

def create_tables():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id            INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id       INTEGER NOT NULL,
                word          TEXT    NOT NULL,
                translation   TEXT    NOT NULL,
                interval_days INTEGER NOT NULL DEFAULT 1,
                due_date      TEXT    NOT NULL DEFAULT (date('now')),
                UNIQUE (user_id,word)
            )
        """)