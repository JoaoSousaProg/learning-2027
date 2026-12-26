from fastapi.testclient import TestClient
import os
os.environ["DB_PATH"] = "test.db"
if os.path.exists("test.db"):
    os.remove("test.db")
from main import app
import db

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