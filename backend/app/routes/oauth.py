from fastapi import APIRouter
from sqlalchemy.orm import Session
from fastapi import Depends

from app.config.db import get_db
from app.models.user import User

from pydantic import BaseModel

router = APIRouter(
    prefix="/oauth",
    tags=["OAuth"]
)

class GoogleUser(BaseModel):
    name: str
    email: str
    image: str | None = None


@router.post("/google")
def sync_google_user(
    data: GoogleUser,
    db: Session = Depends(get_db)
):

    existing_user = (
        db.query(User)
        .filter(
            User.email == data.email
        )
        .first()
    )

    if existing_user:
        return {
            "message": "User exists",
            "user_id": existing_user.id
        }

    user = User(
        name=data.name,
        email=data.email,
        image=data.image,
        provider="google"
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "message": "User created",
        "user_id": user.id
    }