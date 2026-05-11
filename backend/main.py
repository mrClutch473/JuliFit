from fastapi import FastAPI
from core.database import engine, Base

from models.User import User
from models.Workout import Workout
from models.Exercise import Exercise

from api.v1.auth import router as auth_router
from api.v1.workouts import router as workout_router
from api.v1.user import router as user_router
from api.v1.exercise import router as exercise_router

from config.settings import settings

app = FastAPI(title=settings.PROJECT_TITLE)

app.include_router(auth_router, prefix="/api/v1")
app.include_router(workout_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
app.include_router(exercise_router, prefix="/api/v1")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.get("/health")
async def health_check():
    return {"status": "ok"}