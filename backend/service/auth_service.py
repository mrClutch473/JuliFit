from fastapi import HTTPException
from datetime import timedelta
from sqlalchemy.ext.asyncio import AsyncSession

from schemas.User import UserCreate, UserLogin, UserInDB, UserUpdate, UserResponse
from schemas.Token import TokenResponse
from repository.user_repo import UserRepository
from core.database import async_session
from core.security import hash_password, verify_password, create_access_token, decode_token
from models.User import User

class AuthService:

    def __init__(self, db: AsyncSession):
        self.user_repo = UserRepository(db)

    async def register(self, payload: UserCreate) -> TokenResponse:
        if await self.user_repo.get_user_by_email(payload.email):
            raise HTTPException(status_code=400, detail="Email already registered")
        hashed_password = hash_password(payload.password)
        new_user = UserInDB(name=payload.name, email=payload.email, hashed_password=hashed_password)
        user = await self.user_repo.create_user(new_user)
        access_token = create_access_token(data={"sub": str(user.id)})
        refresh_token = create_access_token(data={"sub": str(user.id)}, expires_delta=timedelta(days=30))
        token = TokenResponse(access_token=access_token, refresh_token=refresh_token)
        return token

    async def login(self, payload: UserLogin) -> TokenResponse:
        user = await self.user_repo.get_user_by_email(payload.email)
        if not user:
            raise HTTPException(status_code=400, detail="No users with this Email")
        if not verify_password(payload.password, user.hashed_password):
            raise HTTPException(status_code=400, detail="Incorrect password")
        access_token = create_access_token(data={"sub": str(user.id)})
        refresh_token = create_access_token(data={"sub": str(user.id)}, expires_delta=timedelta(days=30))
        return TokenResponse(access_token=access_token, refresh_token=refresh_token)

    async def update(self, payload: UserUpdate, user: User) -> UserResponse:
        data = payload.model_dump(exclude_none=True)
        return await self.user_repo.update_user(user.id, data)
