
# from fastapi import APIRouter, HTTPException
# from pydantic import BaseModel
# from openai import OpenAIError

# from app.services.ai_service import ai_service

# router = APIRouter()

# class ChatRequest(BaseModel):
#     message: str


# class ChatResponse(BaseModel):
#     answer: str


# @router.post("/chat", response_model=ChatResponse)
# def chat(request: ChatRequest):

#     if not request.message.strip():
#         raise HTTPException(
#             status_code=400,
#             detail="Message cannot be empty"
#         )

#     try:
#         answer = ai_service.generate_response(request.message)

#         return ChatResponse(answer=answer)

#     except OpenAIError:
#         raise HTTPException(
#             status_code=502,
#             detail="AI service is temporarily unavailable"
#         )

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAIError
from app.services.ai_service import ai_service

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    answer: str

@router.post("/chat",response_model = ChatResponse)

def chat(request: ChatRequest):
    if not request.message.strip():
        raise HTTPException(
            status_code= 400,
            detail = "Message cannot be empty"
        )

    try:
        answer = ai_service.generate_response(request.message)
        return ChatResponse(answer=answer)

    except OpenAIError:
        raise HTTPException(
            status_code= 502,
            detail="AI service is temporary unavailable"
        )