from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field
from .rag import Index, answer
from .ui import PAGE

app = FastAPI(title="DocQA")
index = Index()

class Question(BaseModel):
    question: str = Field(min_length=3, max_length=500)

@app.get("/", response_class=HTMLResponse)
def root():
    return HTMLResponse(PAGE)

@app.post("/ask")
def ask(q: Question):
    hits = index.search(q.question)
    try:
        text = answer(q.question, hits)
    except (OSError, KeyError, ValueError):
        raise HTTPException(502, "Language model request failed")
    return {"answer": text, "sources": hits}
