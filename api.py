import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


@app.get("/books")
def get_books():
    connection = sqlite3.connect("books.db")
    rows = connection.execute("SELECT * FROM book").fetchall()
    connection.close()
    return rows

class Book(BaseModel):
    title: str
    pages: int


@app.post("/book")
def adding_book(book: Book):
    connection = sqlite3.connect("books.db")
    connection.execute(
        "INSERT INTO book (title, pages) VALUES (?, ?)",
        (book.title, book.pages)
    )
    connection.commit()
    connection.close()
    return "You added " + book.title