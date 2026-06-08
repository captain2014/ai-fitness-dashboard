from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.db import get_db

from app.models.workout import Workout
from app.models.meal import Meal
from app.models.body_metrics import BodyMetrics

router = APIRouter(
    prefix="/fitness-score",
    tags=["Fitness Score"]
)

@router.get("/")
def calculate_fitness_score(
    db: Session = Depends(get_db)
):

    workouts = db.query(
        Workout
    ).all()

    meals = db.query(
        Meal
    ).all()

    metrics = db.query(
        BodyMetrics
    ).all()

    # -------------------
    # Workout Score (40)
    # -------------------

    workout_score = min(
        len(workouts) * 8,
        40
    )

    # -------------------
    # Nutrition Score (25)
    # -------------------

    nutrition_score = min(
        len(meals) * 5,
        25
    )

    # -------------------
    # Body Fat Score (20)
    # -------------------

    body_score = 10

    if metrics:

        latest_body_fat = (
            metrics[-1].body_fat
        )

        if latest_body_fat <= 15:
            body_score = 20

        elif latest_body_fat <= 20:
            body_score = 17

        elif latest_body_fat <= 25:
            body_score = 14

        else:
            body_score = 10

    # -------------------
    # Activity Score (15)
    # -------------------

    total_duration = sum(
        workout.duration
        for workout in workouts
    )

    activity_score = min(
        total_duration // 30,
        15
    )

    overall_score = (
        workout_score
        + nutrition_score
        + body_score
        + activity_score
    )

    return {
        "overall": overall_score,

        "workout": workout_score,

        "nutrition": nutrition_score,

        "body": body_score,

        "activity": activity_score
    }