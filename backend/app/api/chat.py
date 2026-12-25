import logging
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.rag.generator import rag_generator

router = APIRouter()


class ChatRequest(BaseModel):
    message: str


class Source(BaseModel):
    filename: str
    chunk_index: int


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    try:
        result = rag_generator.generate_answer(
            request.message
        )

        return ChatResponse(
            answer=result["answer"],
            sources=result["sources"]
        )

    except Exception:
        logging.exception("EnterpriseIQ chat processing failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question."
        )
