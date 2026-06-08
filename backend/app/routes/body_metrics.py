from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.models.body_metrics import BodyMetrics
from app.schemas.body_metrics import BodyMetricsCreate
from app.config.db import get_db

router = APIRouter(
    prefix="/body-metrics",
    tags=["Body Metrics"]
)

@router.post("/")
def create_metrics(
    data: BodyMetricsCreate,
    db: Session = Depends(get_db)
):
    metric = BodyMetrics(**data.dict())

    db.add(metric)
    db.commit()
    db.refresh(metric)

    return metric

@router.get("/")
def get_metrics(
    db: Session = Depends(get_db)
):
    return db.query(
        BodyMetrics
    ).all()