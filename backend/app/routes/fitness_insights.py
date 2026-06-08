from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.config.db import get_db

from app.models.workout import Workout
from app.models.meal import Meal
from app.models.body_metrics import BodyMetrics

from app.services.gemini_service import ask_gemini

router = APIRouter(
    prefix="/fitness-insights",
    tags=["AI Insights"]
)

@router.get("/")
def generate_insights(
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

    total_workouts = len(workouts)

    total_calories = sum(
        w.calories
        for w in workouts
    )

    total_meals = len(meals)

    latest_weight = (
        metrics[-1].weight
        if metrics else 0
    )

    latest_body_fat = (
        metrics[-1].body_fat
        if metrics else 0
    )

    prompt = f"""
    You are a professional fitness coach.

    Analyze this user:

    Weight:
    {latest_weight} kg

    Body Fat:
    {latest_body_fat} %

    Workouts Logged:
    {total_workouts}

    Calories Burned:
    {total_calories}

    Meals Logged:
    {total_meals}

    Provide:

    1. Strengths
    2. Weaknesses
    3. Recommendations
    4. Next Week Goals

    Keep response concise.
    """

    insights = ask_gemini(prompt)

    return {
        "insights": insights
    }