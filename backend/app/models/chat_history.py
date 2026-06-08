from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from datetime import datetime

from app.database import Base

class ChatHistory(Base):
    __tablename__ = "chat_history"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    message = Column(Text)

    response = Column(Text)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )