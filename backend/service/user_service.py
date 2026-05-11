from sqlalchemy.ext.asyncio import AsyncSession

from repository.user_repo import UserRepository
from models.User import User
from schemas.User import UserInfoResponse
from repository.workout_repo import WorkoutRepository
from schemas.Workout import UserWorkoutsResponse

class UserService:

    def __init__(self, db: AsyncSession):
        self.user_repo = UserRepository(db)
        self.workout_repo = WorkoutRepository(db)

    async def get_info(self, user: User) -> UserInfoResponse:
        user_workouts = await self.workout_repo.get_user_workouts(user.id)
        if user_workouts:
            formated_user_workouts = []
            for workout in user_workouts:
                formated_user_workouts.append(UserWorkoutsResponse(
                    id=workout.id,
                    name=workout.name,
                    description=workout.description,
                    category=workout.category,
                    difficulty=workout.difficulty,
                    time=workout.time,
                    exercises=workout.exercises,
                    status=workout.status,
                    created_at=workout.created_at
                ))
        else:
            formated_user_workouts = None

        response = UserInfoResponse(
            name=user.name,
            email=user.email,
            age=user.age,
            height=user.height,
            weight=user.weight,
            sex=user.sex,
            goal=user.goal,
            activity_lvl=user.activity_lvl,
            gym_level=user.gym_level,
            workouts=formated_user_workouts
        )
        return response