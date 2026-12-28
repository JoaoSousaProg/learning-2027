from dotenv import load_dotenv 
import os
import psycopg

load_dotenv()

DATABASE_KEY = os.getenv("DATABASE_URL")


with psycopg.connect(DATABASE_KEY) as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT version();")
        print(cur.fetchone()[0])


def create_tables():
    with psycopg.connect(DATABASE_KEY) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS words (
                id            SERIAL PRIMARY KEY,
                user_id       INTEGER NOT NULL,
                word          TEXT    NOT NULL,
                translation   TEXT    NOT NULL,
                interval_days INTEGER NOT NULL DEFAULT 1,
                due_date DATE NOT NULL DEFAULT CURRENT_DATE,
                UNIQUE (user_id,word)
            )
        """)

create_tables()