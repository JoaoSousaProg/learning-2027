import os
import psycopg




def get_connection():
    database_url = os.getenv("DATABASE_URL")
    return psycopg.connect(database_url)


def add_word(user_id, word, translation):
    try:
        with get_connection() as conn:
            conn.execute(
                "INSERT INTO words (user_id, word, translation) VALUES (%s, %s, %s)",
                (user_id, word.strip().lower(), translation.strip().lower()),
            )
        return True
    except(psycopg.errors.UniqueViolation):
        return False

def delete_word(user_id, word):
        with get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM words WHERE user_id = %s AND word = %s",
                (user_id, word.strip().lower()),
            )
            return cursor.rowcount

def get_words(user_id):
    with get_connection() as conn:
            rows = conn.execute(
                 "SELECT word,translation FROM words WHERE user_id = %s",
                 (user_id,),
            ).fetchall()
            return  [{"word": w, "translation": t} for w, t in rows]


def get_due_word(user_id):
     with get_connection() as conn:
            return conn.execute(
                 "SELECT id,word,translation,interval_days FROM words WHERE user_id = %s and due_date<=CURRENT_DATE order by due_date asc limit 1" ,
                 (user_id,),
            ).fetchone()

def update_word(word_id, new_interval):
     with get_connection() as conn:
        conn.execute(
            "UPDATE words SET interval_days = %s, due_date = CURRENT_DATE + %s WHERE id = %s",
            (new_interval, new_interval, word_id),
        )


def count_words(user_id):
     with get_connection() as conn:
             return conn.execute(
                  "SELECT COUNT(*) FROM words WHERE user_id = %s",
                  (user_id,)
             ).fetchone()[0]

def count_due_words(user_id):
     with get_connection() as conn:
             return conn.execute(
                  "SELECT COUNT(*) FROM words WHERE user_id = %s AND due_date<=CURRENT_DATE",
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
                id            SERIAL PRIMARY KEY,
                user_id       BIGINT NOT NULL,
                word          TEXT    NOT NULL,
                translation   TEXT    NOT NULL,
                interval_days INTEGER NOT NULL DEFAULT 1,
                due_date DATE NOT NULL DEFAULT CURRENT_DATE,
                UNIQUE (user_id,word)
            )
        """)