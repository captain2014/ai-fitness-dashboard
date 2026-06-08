from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.workout import Workout
from app.schemas.workout import WorkoutCreate
from app.config.db import get_db
from app.auth.dependencies import get_current_user
from app.models.user import User



router = APIRouter(
    prefix="/workouts",
    tags=["Workouts"]
)
@router.get("/stats")
def get_workout_stats(
    db: Session = Depends(get_db)
):
    total_workouts = db.query(
        Workout
    ).count()

    total_calories = db.query(
        func.sum(Workout.calories)
    ).scalar() or 0

    total_duration = db.query(
        func.sum(Workout.duration)
    ).scalar() or 0
@router.get("/my")
def get_my_workouts(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    email = current_user["sub"]

    user = db.query(User).filter(
        User.email == email
    ).first()

    workouts = db.query(Workout).filter(
        Workout.user_id == user.id
    ).all()

    return workouts

    return {
        "total_workouts": total_workouts,
        "total_calories": total_calories,
        "total_duration": total_duration
    }

@router.get("/chart")
def get_chart_data(
    db: Session = Depends(get_db)
):
    workouts = db.query(
        Workout
    ).all()

    chart_data = []

    for workout in workouts:
        chart_data.append({
            "date": workout.created_at.strftime("%Y-%m-%d"),
            "calories": workout.calories
        })

    return chart_data
@router.post("/")
def create_workout(
    workout: WorkoutCreate,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    email = current_user["sub"]

    user = db.query(User).filter(
        User.email == email
    ).first()

    new_workout = Workout(
        user_id=user.id,
        title=workout.title,
        category=workout.category,
        duration=workout.duration,
        calories=workout.calories
    )

    db.add(new_workout)
    db.commit()
    db.refresh(new_workout)

    return new_workout

@router.get("/")
def get_workouts(
    db: Session = Depends(get_db)
):
    return db.query(Workout).all()

@router.delete("/{workout_id}")
def delete_workout(
    workout_id: int,
    db: Session = Depends(get_db)
):
    workout = db.query(
        Workout
    ).filter(
        Workout.id == workout_id
    ).first()

    if not workout:
        raise HTTPException(
            status_code=404,
            detail="Workout not found"
        )

    db.delete(workout)
    db.commit()

    return {
        "message": "Deleted"
    }