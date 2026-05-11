from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from schemas.Workout import WorkoutInDB
from models.Workout import Workout

class WorkoutRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    def add_workout(self, payload: WorkoutInDB) -> Workout:
        new_workout = Workout(
            name=payload.name,
            description=payload.description,
            category=payload.category,
            difficulty=payload.difficulty,
            time=payload.time,
            exercises=payload.exercises,
            user_id=payload.user_id,
            status=payload.status
        )
        self.db.add(new_workout)
        return new_workout

    async def commit_all(self, workouts: list[Workout]) -> list[Workout]:
        await self.db.commit()
        for workout in workouts:
            await self.db.refresh(workout)
        return workouts

    async def get_user_workouts(self, user_id: int) -> list[Workout]:
        result = await self.db.execute(
            select(Workout).where(Workout.user_id == user_id)
        )
        return result.scalars().all()

    async def get_workout_by_id(self, workout_id: int) -> Workout | None:
        result = await self.db.execute(select(Workout).where(Workout.id == workout_id))
        return result.scalars().first()