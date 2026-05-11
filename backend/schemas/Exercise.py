from pydantic import BaseModel
from typing import Optional

class ExerciseInDB(BaseModel):
    name: str
    workout_id: int
    status: str
    sets: int
    rest_time: int
    order: int
    description: str
    reps: int
    weight: Optional[int] = None
    code_name: str

class ExerciseResponse(BaseModel):
    id: int
    name: str
    workout_id: int
    status: str
    sets: int
    rest_time: int
    order: int
    description: str
    reps: int
    weight: Optional[int] = None
    code_name: str

    class Config:
        from_attributes = True