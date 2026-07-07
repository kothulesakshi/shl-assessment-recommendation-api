from fastapi import FastAPI
from pydantic import BaseModel

from chat import get_chat_response

app = FastAPI(
    title="SHL Assessment Recommendation API"
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():

    return {
        "message": "SHL API Running"
    }


@app.get("/health")
def health():

    return {
        "status": "ok"
    }


@app.post("/chat")
def chat(req: ChatRequest):

    return get_chat_response(req.message)