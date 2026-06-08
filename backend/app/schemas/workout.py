from pydantic import BaseModel

class WorkoutCreate(BaseModel):
    title: str
    category: str
    duration: int
    calories: int