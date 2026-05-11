from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from schemas.Exercise import ExerciseInDB
from models.Exercise import Exercise

class ExerciseRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    def add_exercise(self, payload: ExerciseInDB) -> Exercise:
        new_exercise = Exercise(
            name=payload.name,
            workout_id=payload.workout_id,
            status=payload.status,
            sets=payload.sets,
            rest_time=payload.rest_time,
            order=payload.order,
            description=payload.description,
            reps=payload.reps,
            weight=payload.weight,
            code_name=payload.code_name
        )
        self.db.add(new_exercise)
        return new_exercise

    async def commit_all(self, exercises: list[Exercise]) -> list[Exercise]:
        await self.db.commit()
        for exercise in exercises:
            await self.db.refresh(exercise)
        return exercises