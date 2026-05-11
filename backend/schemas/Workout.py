from pydantic import BaseModel
from datetime import datetime

class CreateWorkoutResponse(BaseModel):
    id: int
    name: str
    description: str
    category: int
    difficulty: int
    time: int
    exercises: int
    user_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

class UserWorkoutsResponse(BaseModel):
    id: int
    name: str
    description: str
    category: int
    difficulty: int
    time: int
    exercises: int
    status: str
    created_at: datetime

class WorkoutInDB(BaseModel):
    name: str
    description: str
    category: int
    difficulty: int
    time: int
    exercises: int
    user_id: int
    status: str

class WorkoutInfo(BaseModel):
    name: str
    description: str
    category: int
    difficulty: int
    time: int
    exercises: int