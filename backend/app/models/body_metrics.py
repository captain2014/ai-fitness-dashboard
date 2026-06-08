from sqlalchemy import (
    Column,
    Integer,
    Float,
    DateTime,
    ForeignKey
)

from datetime import datetime
from app.database import Base

class BodyMetrics(Base):
    __tablename__ = "body_metrics"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )
    user_id = Column(
    Integer,
    ForeignKey("users.id")
    )

    weight = Column(Float)

    body_fat = Column(Float)

    chest = Column(Float)

    waist = Column(Float)

    arms = Column(Float)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )