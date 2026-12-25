from fastapi import FastAPI

app=FastAPI()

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
