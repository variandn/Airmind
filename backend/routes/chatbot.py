from fastapi import APIRouter, Depends
from pydantic import BaseModel
from ..services.chatbot import ChatbotService
from ..database import get_database

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

@router.post("/query")
async def chat_query(request: ChatRequest, db = Depends(get_database)):
    # 1. Fetch latest data for context
    latest_doc = await db.air_quality.find_one(sort=[("timestamp", -1)])
    current_data = latest_doc if latest_doc else {}
    
    # 2. Get AI Response
    response = await ChatbotService.get_response(request.message, current_data)
    
    return {"response": response}
