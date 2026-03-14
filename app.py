from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/")
def home():
    return {"message": "hello kaisa hai bhai"}

@app.get("/contacts")
def contacts():
    return {"message": "welcome to the contact page"}


uvicorn.run(app)


