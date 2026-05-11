from pydantic import EmailStr
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from fastapi import HTTPException

from schemas.User import UserCreate, UserInDB
from models.User import User

class UserRepository:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_user_by_email(self, email: EmailStr):
        user = await self.db.execute(select(User).where(User.email == email))
        return user.scalar_one_or_none()

    async def get_user_by_id(self, user_id: int):
        user = await self.db.execute(select(User).where(User.id == user_id))
        return user.scalar_one_or_none()

    async def create_user(self, payload: UserInDB):
        new_user = User(name=payload.name, email=payload.email, hashed_password=payload.hashed_password)
        self.db.add(new_user)
        await self.db.commit()
        await self.db.refresh(new_user)
        return new_user

    async def update_user(self, user_id: int, data: dict):
        user = await self.get_user_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        for key, value in data.items():
            setattr(user, key, value)

        await self.db.commit()
        await self.db.refresh(user)
        return user