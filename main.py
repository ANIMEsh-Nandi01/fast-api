from fastapi import FastAPI

app = FastAPI()

@app.get("/") #endpoint
def home():
    return {"message": "my first API "}

@app.get("/about") #MORE endpoint
def about():
    return {"message": "your more endpoint "}
@app.get("/con") #MORE endpoint
def con():
    return {"message": "yourpoint "}

@app.get("/hom") #MORE endpoint
def hom():
    return {"message": "endpoint "}

