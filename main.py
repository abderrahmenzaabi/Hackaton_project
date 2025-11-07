from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from pipeline import add_to_chroma
from model import generate_answer

app = FastAPI(title="University Chatbot API")

class Docs(BaseModel):
    texts: List[str]

class Query(BaseModel):
    question: str

@app.post("/add_docs")
def add_documents(docs: Docs):
    try:
        # Convert texts to dicts for pipeline.py
        data_list = [{"id": f"doc_{i}", "text": text} for i, text in enumerate(docs.texts)]
        add_to_chroma(data_list)
        return {"status": "success", "message": f"{len(docs.texts)} documents added/updated."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/ask")
def ask_question(query: Query):
    try:
        answer = generate_answer(query.question)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
