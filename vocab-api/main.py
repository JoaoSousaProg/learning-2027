from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

import vocab_core.db as db

app = FastAPI()


@app.get("/")
async def root():
    return {"msg": "Hello World"}

@app.get("/users")
def get_users() -> list[int]:
    return db.get_user_ids()

@app.get("/users/{user_id}/words")
def get_user_words(user_id: int) -> list[dict[str,str]]:
    return db.get_words(user_id)

@app.get("/users/{user_id}/stats")
def get_user_stats(user_id: int) -> dict[str,int]:
    return {"total": db.count_words(user_id), "due": db.count_due_words(user_id)}


@app.get("/users/{user_id}/due")
def get_user_next_due_word(user_id: int):
    item = db.get_due_word(user_id)
    if item is None:
        raise HTTPException(status_code=404, detail="No due words")
    word_id,word,translation,interval_days = item
    return {"id": word_id, "word": word, "translation": translation, "interval_days": interval_days}

class WordItem(BaseModel):
    word: str
    translation: str

@app.post("/users/{user_id}/words")
def add(user_id: int,word_item: WordItem):
    if db.add_word(user_id,word_item.word,word_item.translation):
        return {"word": word_item.word , "translation": word_item.translation}
    raise HTTPException(status_code=409, detail="Word already exists")

@app.delete("/users/{user_id}/words/{word}")
def delete_user_word(user_id: int,word: str):
    if db.delete_word(user_id,word):
        return {"deleted": word}
    raise HTTPException(status_code=404, detail="Word not found")