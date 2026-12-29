from dotenv import load_dotenv 
import os
import psycopg

load_dotenv()

DATABASE_KEY = os.getenv("DATABASE_URL")


def add_word(user_id, word, translation):
    try:
        with psycopg.connect(DATABASE_KEY) as conn:
            conn.execute(
                "INSERT INTO words (user_id, word, translation) VALUES (%s, %s, %s)",
                (user_id, word.strip().lower(), translation.strip().lower()),
            )
        return True
    except(psycopg.errors.UniqueViolation):
        return False


def get_words(user_id):
    with psycopg.connect(DATABASE_KEY) as conn:
            rows = conn.execute(
                 "SELECT word,translation FROM words WHERE user_id = %s",
                 (user_id,),
            ).fetchall()
            return  [{"word": w, "translation": t} for w, t in rows]


def delete_word(user_id, word):
        with psycopg.connect(DATABASE_KEY) as conn:
            cursor = conn.execute(
                "DELETE FROM words WHERE user_id = %s AND word = %s",
                (user_id, word.strip().lower()),
            )
            return cursor.rowcount


def get_user_ids():
     with psycopg.connect(DATABASE_KEY) as conn:
             rows = conn.execute(
                  "SELECT DISTINCT user_id FROM words",
             ).fetchall()
             return  [pair[0] for pair in rows]


def get_due_word(user_id):
     with psycopg.connect(DATABASE_KEY) as conn:
            return conn.execute(
                 "SELECT id,word,translation,interval_days FROM words WHERE user_id = %s and due_date<=CURRENT_DATE order by due_date asc limit 1" ,
                 (user_id,),
            ).fetchone()

def update_word(word_id, new_interval):
    with psycopg.connect(DATABASE_KEY) as conn:
        conn.execute(
            "UPDATE words SET interval_days = %s, due_date = CURRENT_DATE + %s WHERE id = %s",
            (new_interval, new_interval, word_id),
        )


add_word(1, "kucing", "cat")

due = get_due_word(1)
print(due)            # (id, 'kucing', 'cat', 1)

update_word(due[0], 3)
print(get_due_word(1))