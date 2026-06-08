from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.config.db import get_db
from fastapi.responses import FileResponse
from app.models.workout import Workout
from app.models.meal import Meal
from app.models.body_metrics import BodyMetrics

from app.services.gemini_service import ask_gemini

router = APIRouter(
    prefix="/weekly-report",
    tags=["Weekly Report"]
)

from app.services.pdf_service import (create_report_pdf)

@router.get("/pdf")
def download_report_pdf(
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

    latest_weight = (
        metrics[-1].weight
        if metrics else "Unknown"
    )

    prompt = f"""
    Create a weekly fitness report.

    Workouts:
    {total_workouts}

    Calories Burned:
    {total_calories}

    Current Weight:
    {latest_weight}

    Include:
    - Summary
    - Strengths
    - Weaknesses
    - Recommendations
    """

    report = ask_gemini(prompt)

    filename = "weekly_report.pdf"

    create_report_pdf(
        report,
        filename
    )

    return FileResponse(
        filename,
        media_type="application/pdf",
        filename="weekly_report.pdf"
    )


@router.get("/")
def generate_weekly_report(
    db: Session = Depends(get_db)
):

    workouts = db.query(Workout).all()

    meals = db.query(Meal).all()

    metrics = db.query(BodyMetrics).all()

    total_workouts = len(workouts)

    total_calories_burned = sum(
        workout.calories
        for workout in workouts
    )

    total_workout_minutes = sum(
        workout.duration
        for workout in workouts
    )

    total_meal_calories = sum(
        meal.calories
        for meal in meals
    )

    latest_weight = (
        metrics[-1].weight
        if metrics else "Unknown"
    )

    latest_body_fat = (
        metrics[-1].body_fat
        if metrics else "Unknown"
    )

    prompt = f"""
    Create a professional weekly fitness report.

    Data:

    Total Workouts:
    {total_workouts}

    Calories Burned:
    {total_calories_burned}

    Workout Minutes:
    {total_workout_minutes}

    Calories Consumed:
    {total_meal_calories}

    Current Weight:
    {latest_weight}

    Current Body Fat:
    {latest_body_fat}

    Include:

    1. Performance Summary
    2. Strengths
    3. Weaknesses
    4. Recommendations
    5. Next Week Goals
    """

    report = ask_gemini(prompt)

    return {
        "report": report,

        "stats": {
            "workouts": total_workouts,
            "calories_burned": total_calories_burned,
            "workout_minutes": total_workout_minutes,
            "calories_consumed": total_meal_calories,
            "weight": latest_weight,
            "body_fat": latest_body_fat
        }
    }