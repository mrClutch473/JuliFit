from fastapi import APIRouter, Depends

from core.dependencies import get_db
from config.settings import settings
from schemas.Workout import CreateWorkoutResponse
from service.workout_service import WorkoutService
from models.Workout import Workout
from core.dependencies import get_current_user

router = APIRouter(prefix="/workouts", tags=["workouts"])

@router.post("/create_weekly_trainings")
async def create_weekly_trainings(user=Depends(get_current_user), db=Depends(get_db)) -> list[CreateWorkoutResponse]:
    service = WorkoutService(db)
    workouts = await service.create_weekly_trainings(user)
    new_workouts = await service.workouts_in_db(workouts, user)
    return new_workouts

@router.get("/get_user_workouts")
async def get_user_workouts(user=Depends(get_current_user), db=Depends(get_db)) -> list[CreateWorkoutResponse]:
    service = WorkoutService(db)
    workouts = await service.get_workouts(user)
    return workouts