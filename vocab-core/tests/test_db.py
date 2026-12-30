import os
from dotenv import load_dotenv

load_dotenv()

os.environ["DATABASE_URL"] = os.environ["TEST_DATABASE_URL"]

from vocab_core import db


with db.get_connection() as conn:
    conn.execute(
        "DROP TABLE IF EXISTS words"
    )

db.create_tables()


def test_add_word_and_duplicate():
    assert db.add_word(1, "kucing", "cat")
    assert not db.add_word(1, "kucing", "cat")

def test_add_word_normalization():
    assert db.add_word(2, "Kucing ", " Cat ")
    assert not db.add_word(2, "kucing", "cat")


def test_delete_and_no_word():
    db.add_word(3, "kucing", "cat")
    assert db.delete_word(3, "Kucing ")
    assert not db.delete_word(3, "kucing")

def test_count_words():
    db.add_word(4, "kucing", "cat")
    assert db.count_words(4) == 1
    assert db.count_due_words(4) == 1