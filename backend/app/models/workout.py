from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)

from datetime import datetime
from sqlalchemy import ForeignKey
from app.database import Base

class Workout(Base):
    __tablename__ = "workouts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )
    user_id = Column(
    Integer,
    ForeignKey("users.id")
    )

    title = Column(String)

    category = Column(String)

    duration = Column(Integer)

    calories = Column(Integer)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )