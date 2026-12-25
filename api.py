import sqlite3
from fastapi import FastAPI

app = FastAPI()


@app.get("/books")
def get_books():
    connection = sqlite3.connect("books.db")
    rows = connection.execute("SELECT * FROM book").fetchall()
    connection.close()
    return rows