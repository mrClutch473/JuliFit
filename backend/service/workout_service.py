from fastapi import HTTPException
from datetime import timedelta
from sqlalchemy.ext.asyncio import AsyncSession
import asyncio

from openai import AsyncOpenAI
from pathlib import Path
import json

from repository.workout_repo import WorkoutRepository
from models.User import User
from config.settings import settings
from schemas.Workout import WorkoutInDB
from models.Workout import Workout

client = AsyncOpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=settings.OPENROUTER_API_KEY,
)



class WorkoutService:

    def __init__(self, db: AsyncSession):
        self.workout_repo = WorkoutRepository(db)

    async def create_weekly_trainings(self, user: User) -> list:
        prompt_path = Path(__file__).parent.parent / "prompts" / "workout_prompt.txt"

        with open(prompt_path, "r", encoding="utf-8") as f:
            system_prompt = f.read()

        user_message = f"""
        Рост: {user.height} см
        Вес: {user.weight} кг
        Возраст: {user.age} лет
        Пол: {user.sex}
        Цель: {user.goal}
        Уровень активности: {user.activity_lvl}
        Уровень подготовки в зале: {user.gym_level}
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

                workouts = json.loads(content)
                return workouts
            except Exception as e:
                if attempt == max_retry - 1:
                    raise HTTPException(503, "AI сервис недоступен")
                await asyncio.sleep(2 ** attempt)
        raise HTTPException(status_code=503, detail="AI сервис недоступен после нескольких попыток")

    async def workouts_in_db(self, workouts: list[dict], user: User) -> list[Workout]:
        user_id = user.id
        new_workouts = []
        for workout in workouts:
            payload = WorkoutInDB(
                name=workout.get("name"),
                description=workout.get("description"),
                category=workout.get("category"),
                difficulty=workout.get("difficulty"),
                time=workout.get("time"),
                exercises=workout.get("exercises"),
                user_id=user_id,
                status="untouched"
            )
            new_workouts.append(self.workout_repo.add_workout(payload))

        return await self.workout_repo.commit_all(new_workouts)

    async def get_workouts(self, user: User) -> list[Workout]:
        user_id = user.id
        workouts = await self.workout_repo.get_user_workouts(user_id)
        if not workouts:
            raise HTTPException(status_code=404, detail="Тренировки не найдены")
        return workouts