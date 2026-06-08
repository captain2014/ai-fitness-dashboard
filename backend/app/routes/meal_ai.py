from fastapi import APIRouter
from pydantic import BaseModel

from app.services.gemini_service import ask_gemini

router = APIRouter(
    prefix="/meal-ai",
    tags=["Meal Planner AI"]
)

class MealRequest(BaseModel):
    goal: str

@router.post("/")
def generate_meal_plan(
    request: MealRequest
):
    prompt = f"""
    Create a meal plan for:

    Goal:
    {request.goal}

    Include:

    Breakfast
    Lunch
    Dinner
    Snacks

    Calories
    Protein
    Carbs
    Fat
    """

    response = ask_gemini(prompt)
    return {
        "meal_plan": response
    }