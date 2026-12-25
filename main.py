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
