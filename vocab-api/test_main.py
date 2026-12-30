from fastapi.testclient import TestClient
import os
from main import app
import vocab_core.db as db

os.environ["DATABASE_URL"] = os.environ["TEST_DATABASE_URL"]

with db.get_connection() as conn:
    conn.execute(
        "DROP TABLE IF EXISTS words"
    )

db.create_tables()





client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"msg": "Hello World"}


def test_db():
    response = client.post("/users/1/words",json={"word": "kucing" , "translation": "cat"})
    assert response.status_code == 200
    assert response.json() == {"word": "kucing" , "translation": "cat"}
    response = client.get("/users/1/words")
    assert response.status_code == 200
    assert {"word": "kucing" , "translation": "cat"} in  response.json()
    response = client.post("/users/1/words",json={"word": "kucing" , "translation": "cat"})
    assert response.status_code == 409
    assert response.json() == {"detail" : "Word already exists"}
    response = client.delete("/users/1/words/kucing")
    assert response.status_code == 200
    assert response.json() == {"deleted": "kucing"}
    response = client.delete("/users/1/words/kucing")
    assert response.status_code == 404
    assert response.json() == {"detail" : "Word not found"}
    


def test_missing_translation_returns_422():
    response = client.post("/users/1/words",json={"word": "kucing"})
    assert response.status_code == 422

def test_invalid_user_id():
    response = client.get("/users/abc/words")
    assert response.status_code == 422

def test_stats():
    client.post("/users/2/words",json={"word": "kucing" , "translation": "cat"})
    client.post("/users/2/words",json={"word": "matahari" , "translation": "sun"})
    response = client.get("/users/2/stats")
    assert response.status_code == 200
    assert response.json() == {"total": 2, "due": 2}

def test_due_no_words():
    response = client.get("/users/3/due")
    assert response.status_code == 404

