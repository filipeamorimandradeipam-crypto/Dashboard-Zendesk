"""
REST API routes for text-based chat with the Dress To AI agent.
Can be used by a web widget, WhatsApp integration, or testing.
"""

from pydantic import BaseModel
from fastapi import APIRouter

from app.services.ai_agent import generate_response, generate_greeting

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    session_id: str
    message: str


class ChatResponse(BaseModel):
    session_id: str
    response: str


@router.get("/greeting")
async def get_greeting():
    """Returns the initial greeting message."""
    return {"greeting": generate_greeting()}


@router.post("/message", response_model=ChatResponse)
async def send_message(req: ChatRequest):
    """Send a text message and get an AI response."""
    ai_response = await generate_response(req.session_id, req.message)
    return ChatResponse(session_id=req.session_id, response=ai_response)
