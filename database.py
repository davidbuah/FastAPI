import sqlite3

connection = sqlite3.connect("books.db")

connection.execute("""
    CREATE TABLE IF NOT EXISTS book (
        id INTEGER PRIMARY KEY,
        title TEXT,
        pages INTEGER
    )
""")

connection.commit()
connection.close()
print("Table created")