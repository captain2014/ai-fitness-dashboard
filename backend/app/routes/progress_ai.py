from fastapi import APIRouter
from pydantic import BaseModel

from app.services.gemini_service import ask_gemini

router = APIRouter(
    prefix="/progress-ai",
    tags=["Progress AI"]
)

class ProgressRequest(BaseModel):
    weight: float
    body_fat: float
    goal: str

@router.post("/")
def analyze_progress(
    request: ProgressRequest
):
    prompt = f"""
    User Details:

    Weight: {request.weight} kg
    Body Fat: {request.body_fat} %

    Goal:
    {request.goal}

    Give:

    1. Fat loss timeline
    2. Weekly calorie target
    3. Workout recommendations
    4. Milestones
    """

    response = ask_gemini(prompt)

    return {
        "analysis": response
    }