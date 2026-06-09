from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
import sqlite3

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = "contacts.db"


def init_db():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id    INTEGER PRIMARY KEY AUTOINCREMENT,
                fname TEXT    NOT NULL,
                lname TEXT    NOT NULL,
                email TEXT    NOT NULL UNIQUE
            )
        """)
        conn.commit()


init_db()


# ── Model ─────────────────────────────────────────────────────────────────────

class User(BaseModel):
    fname: str
    lname: str
    email: EmailStr


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/")
def root():
    return {"message": "Welcome to the Contact API"}


@app.get("/users")
def get_users():
    try:
        with sqlite3.connect(DB) as conn:
            cursor = conn.execute("SELECT id, fname, lname, email FROM contacts")
            users = [
                {"id": row[0], "fname": row[1], "lname": row[2], "email": row[3]}
                for row in cursor
            ]
        return {"users": users}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/users/{user_id}")
def get_user(user_id: int):
    try:
        with sqlite3.connect(DB) as conn:
            cursor = conn.execute(
                "SELECT id, fname, lname, email FROM contacts WHERE id = ?",
                (user_id,)
            )
            row = cursor.fetchone()
        if row is None:
            raise HTTPException(status_code=404, detail="User not found")
        return {"id": row[0], "fname": row[1], "lname": row[2], "email": row[3]}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/users", status_code=201)
def add_user(user: User):
    try:
        with sqlite3.connect(DB) as conn:
            cursor = conn.execute(
                "INSERT INTO contacts (fname, lname, email) VALUES (?, ?, ?)",
                (user.fname, user.lname, user.email)
            )
            conn.commit()
            new_id = cursor.lastrowid
        return {"status": "saved", "id": new_id, "name": user.fname}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=409, detail="Email already registered")
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    try:
        with sqlite3.connect(DB) as conn:
            cursor = conn.execute(
                "DELETE FROM contacts WHERE id = ?",
                (user_id,)
            )
            conn.commit()
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"status": "deleted", "id": user_id}
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=str(e))