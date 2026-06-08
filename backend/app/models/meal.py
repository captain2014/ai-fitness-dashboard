from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey
)

from datetime import datetime
from app.database import Base

class Meal(Base):
    __tablename__ = "meals"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )
    user_id = Column(
    Integer,
    ForeignKey("users.id")
    )

    meal_name = Column(String)

    calories = Column(Integer)

    protein = Column(Integer)

    carbs = Column(Integer)

    fat = Column(Integer)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )