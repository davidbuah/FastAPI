from fastapi import FastAPI
#In order to use the post endpoint we import the one below
from pydantic import BaseModel



app=FastAPI()

class Book(BaseModel):
    title: str
    pages: int

books = []


@app.post("/book")
def adding_book(book: Book):
    books.append(book)
    return "You added " + book.title

@app.get("/books")
def get_book():
    return books

@app.get("/food")
def food():
    return "Fufu"

@app.get("/drink")
def drink():
    return "Coca Cola"

#Using the curly  bracket is when you want the user to type in something

@app.get("/eat/{food}")
def eat(food: str):
    return "I am eating "+ food


@app.get("/city/{city}")
def town(city:str):
    return "I live in " + city

@app.get("/learn/{subject}")
def learn(subject:str):
    return "I am learning "+ subject


@app.get("/square/{value}")
def find_square(value: int):
    return value*value

@app.get("/total/{num1}/{num2}")
def total(num1: int, num2: int):
    return num1+num2
