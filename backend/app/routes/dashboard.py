from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.config.db import get_db
from app.models.workout import Workout
from app.models.meal import Meal
from app.models.body_metrics import BodyMetrics

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)

@router.get("/summary")
def get_dashboard_summary(
    db: Session = Depends(get_db)
):
    workouts = db.query(Workout).all()
    meals = db.query(Meal).all()
    metrics = db.query(BodyMetrics).all()

    total_workouts = len(workouts)

    calories_burned = sum(
        w.calories for w in workouts
    )

    calories_consumed = sum(
        m.calories for m in meals
    )

    latest_weight = (
        metrics[-1].weight
        if metrics else 0
    )

    latest_body_fat = (
        metrics[-1].body_fat
        if metrics else 0
    )

    return {
        "weight": latest_weight,
        "body_fat": latest_body_fat,
        "total_workouts": total_workouts,
        "calories_burned": calories_burned,
        "calories_consumed": calories_consumed
    }