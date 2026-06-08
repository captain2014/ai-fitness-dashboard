from pydantic import BaseModel

class MealCreate(BaseModel):
    meal_name: str
    calories: int
    protein: int
    carbs: int
    fat: int