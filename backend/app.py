from fastapi import FastAPI
from pydantic import BaseModel
from backend.rag_pipeline import ask_question

app = FastAPI()

class Query(BaseModel):
    question: str


@app.get("/")
def home():
    return {"message": "SAP Chatbot API Running"}


@app.post("/chat")
def chat(query: Query):

    result = ask_question(query.question)

    return result