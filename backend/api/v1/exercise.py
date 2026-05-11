from fastapi import APIRouter, Depends

from schemas.Workout import WorkoutInfo
from schemas.Exercise import ExerciseResponse
from service.exercise_service import ExerciseService
from core.dependencies import get_db

router = APIRouter(prefix="/exercise", tags=["exercise"])

@router.post("/create_exercises_for_training")
async def create_exercises_for_training(workout_id: int, db=Depends(get_db)) -> list[ExerciseResponse]:
    service = ExerciseService(db)
    exercises = await service.create_exercises_for_workout(workout_id)
    new_exercises = await service.exercise_in_db(exercises, workout_id)
    return new_exercises