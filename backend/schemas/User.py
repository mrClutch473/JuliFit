from pydantic import BaseModel, EmailStr, constr
from typing import Optional
from datetime import datetime

from schemas.Workout import UserWorkoutsResponse

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: constr(min_length=8)

class UserInDB(BaseModel):
    name: str
    email: EmailStr
    hashed_password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    age: int | None
    height: float | None
    weight: float | None
    sex: str | None
    goal: str | None
    activity_lvl: int | None
    gym_level: str | None
    created_at: datetime | None = None

    class Config:
        from_attributes = True

class UserUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    sex: Optional[str] = None
    goal: Optional[str] = None
    activity_lvl: Optional[int] = None
    gym_level: Optional[str] = None

class UserInfoResponse(BaseModel):
    name: str
    email: str
    age: int
    height: float
    weight: float
    sex: str
    goal: str
    activity_lvl: int
    gym_level: str
    workouts: list[UserWorkoutsResponse] | None = None