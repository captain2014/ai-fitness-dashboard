from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.config.db import get_db
from app.models.chat_history import ChatHistory
from app.services.gemini_service import ask_gemini

router = APIRouter(
    prefix="/ai",
    tags=["AI Coach"]
)

class ChatRequest(BaseModel):
    message: str


@router.post("/coach")
def ai_coach(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    try:
        ai_response = ask_gemini(
            request.message
        )

        chat = ChatHistory(
            message=request.message,
            response=ai_response
        )

        db.add(chat)
        db.commit()
        db.refresh(chat)

        return {
            "response": ai_response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.get("/history")
def get_chat_history(
    db: Session = Depends(get_db)
):
    history = (
        db.query(ChatHistory)
        .order_by(ChatHistory.created_at.desc())
        .all()
    )

    return history