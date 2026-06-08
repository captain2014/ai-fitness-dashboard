from pydantic import BaseModel

class BodyMetricsCreate(BaseModel):
    weight: float
    body_fat: float
    chest: float
    waist: float
    arms: float