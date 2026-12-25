import sqlite3

connection = sqlite3.connect("books.db")

connection.execute(
    "INSERT INTO book (title, pages) VALUES (?, ?)",
    ("Things Fall Apart", 209)
)
connection.commit()

rows = connection.execute("SELECT * FROM book")
print(rows.fetchall())

connection.close()