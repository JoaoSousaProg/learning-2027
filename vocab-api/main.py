from fastapi import FastAPI

import db

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/users")
def get_users():
    return db.get_user_ids()

@app.get("/users/{user_id}/words")
def get_user_words(user_id: int):
    return db.get_words(user_id)