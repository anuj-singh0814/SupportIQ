from fastapi import APIRouter
from app.services.ai_service import generate_reply

router = APIRouter(prefix="/ai", tags=["ai"])

@router.post("/suggest-reply")
def suggest(data: dict):
    return {"reply": generate_reply(data["text"])}
