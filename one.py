import sqlite3
import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

app = FastAPI()

conn = sqlite3.connect("address_book.db", check_same_thread=False)
conn.row_factory = sqlite3.Row
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL
    )
""")
conn.commit()


class UserInput(BaseModel):
    first_name: str
    last_name: str


@app.get("/")
def home():
    return RedirectResponse("/users/")


@app.get("/users/")
def list_users():
    rows = conn.execute("SELECT id, first_name, last_name FROM users").fetchall()
    return [dict(row) for row in rows]


@app.post("/users/", status_code=201)
def create_user(user: UserInput):
    cursor = conn.execute(
        "INSERT INTO users (first_name, last_name) VALUES (?, ?)",
        (user.first_name, user.last_name),
    )
    conn.commit()
    return {"id": cursor.lastrowid, "first_name": user.first_name, "last_name": user.last_name}


@app.get("/users/{user_id}")
def get_user(user_id: int):
    row = conn.execute("SELECT id, first_name, last_name FROM users WHERE id = ?", (user_id,)).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="User not found")
    return dict(row)


@app.put("/users/{user_id}")
def update_user(user_id: int, user: UserInput):
    cursor = conn.execute(
        "UPDATE users SET first_name = ?, last_name = ? WHERE id = ?",
        (user.first_name, user.last_name, user_id),
    )
    conn.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, "first_name": user.first_name, "last_name": user.last_name}


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    cursor = conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"deleted": True, "id": user_id}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)