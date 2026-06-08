from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.models.chat_history import ChatHistory
from app.routes.auth import router as auth_router
from app.routes.workout import router as workout_router
from app.database import engine, Base
from app.routes.ai import router as ai_router
from app.routes.meal import router as meal_router
from app.routes.meal_ai import router as meal_ai_router
from app.routes.body_metrics import router as body_metrics_router
from app.routes.progress_ai import router as progress_ai_router
from app.routes.dashboard import router as dashboard_router
from app.routes.weekly_report import router as weekly_report_router
from app.routes.oauth import router as oauth_router
from app.routes.fitness_score import router as fitness_score_router
from app.routes.fitness_insights import router as fitness_insights_router






Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(fitness_insights_router)

app.include_router(fitness_score_router)
app.include_router(oauth_router)
app.include_router(weekly_report_router)
app.include_router(dashboard_router)
app.include_router(progress_ai_router)
app.include_router(body_metrics_router)
app.include_router(meal_ai_router)
app.include_router(meal_router)
app.include_router(auth_router)
app.include_router(ai_router)
app.include_router(workout_router)
@app.get("/")
def home():
    return {
        "message": "AI Fitness API Running"
    }