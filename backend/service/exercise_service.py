from fastapi import HTTPException
from datetime import timedelta
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio

from openai import AsyncOpenAI
from pathlib import Path
import json

from repository.exercise_repo import ExerciseRepository
from repository.workout_repo import WorkoutRepository
from config.settings import settings
from models.Exercise import Exercise
from schemas.Exercise import ExerciseInDB

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)

class ExerciseService:

    def __init__(self, db: AsyncSession):
        self.exercise_repo = ExerciseRepository(db)
        self.workout_repo = WorkoutRepository(db)

    async def create_exercises_for_workout(self, workout_id: int) -> list:
        workout = await self.workout_repo.get_workout_by_id(workout_id)

        if workout is None:
            raise HTTPException(status_code=404, detail="Тренировка не найдена")

        prompt_path = Path(__file__).parent.parent / "prompts" / "exercise_prompt.txt"

        with open(prompt_path, "r", encoding="utf-8") as f:
            system_prompt = f.read()

        user_message = f"""
        Название: {workout.name}
        Описание: {workout.description}
        Категория: {workout.category}
        Сложность: {workout.difficulty}
        Время тренировки: {workout.time}  минут
        Количество упражнений: {workout.exercises}
        """

        max_retry = settings.MAX_RETRY

        for attempt in range(max_retry):
            try:
                response = await client.chat.completions.create(
                    model="deepseek/deepseek-chat-v3-0324",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_message}
                    ]
                )

                content = response.choices[0].message.content
                content = content.strip()
                if content.startswith("```"):
                    content = content.split("```")[1]
                    if content.startswith("json"):
                        content = content[4:]
                content = content.strip()

                exercises = json.loads(content)
                return exercises
            except Exception as e:
                if attempt == max_retry - 1:
                    raise HTTPException(503, "AI сервис недоступен")
                await asyncio.sleep(2 ** attempt)
        raise HTTPException(status_code=503, detail="AI сервис недоступен после нескольких попыток")

    async def exercise_in_db(self, exercises: list[dict], workout_id: int) -> list[Exercise]:
        new_exercises = []
        for exercise in exercises:
            payload = ExerciseInDB(
                name=exercise.get("name"),
                workout_id=workout_id,
                status="untouched",
                sets=exercise.get("sets"),
                rest_time=exercise.get("rest_time"),
                order=exercise.get("order"),
                description=exercise.get("description"),
                reps=exercise.get("reps"),
                weight=exercise.get("weight"),
                code_name=exercise.get("code_name"),

            )
            new_exercises.append(self.exercise_repo.add_exercise(payload))
        return await self.exercise_repo.commit_all(new_exercises)