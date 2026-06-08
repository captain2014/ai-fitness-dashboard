from fastapi import (
    APIRouter,
    Depends
)

from sqlalchemy.orm import Session

from app.models.meal import Meal
from app.schemas.meal import MealCreate
from app.config.db import get_db

router = APIRouter(
    prefix="/meals",
    tags=["Meals"]
)

@router.post("/")
def create_meal(
    meal: MealCreate,
    db: Session = Depends(get_db)
):
    new_meal = Meal(
        meal_name=meal.meal_name,
        calories=meal.calories,
        protein=meal.protein,
        carbs=meal.carbs,
        fat=meal.fat
    )

    db.add(new_meal)
    db.commit()
    db.refresh(new_meal)

    return new_meal

@router.get("/")
def get_meals(
    db: Session = Depends(get_db)
):
    return db.query(Meal).all()