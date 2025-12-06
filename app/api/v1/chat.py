from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from app.core.security import verify_api_key
from app.services.brain import ask_bot

router = APIRouter()

class ChatRequest(BaseModel):
    question: str
    shop_id: str = "shop_01"

@router.post("/ask")
async def chat(request: ChatRequest, api_key: str = Depends(verify_api_key)):
    try:
        answer = ask_bot(request.question, request.shop_id)
        return {"answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))