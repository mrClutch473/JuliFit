from sqlalchemy.ext.asyncio import AsyncSession
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends

from core.database import async_session
from core.security import decode_token
from repository.user_repo import UserRepository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

async def get_db():
    async with async_session() as session:
        yield session

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    try:
        decoded_token = decode_token(token)
        user_id = int(decoded_token.get("sub"))
        user_repo = UserRepository(db)
        user = await user_repo.get_user_by_id(user_id)
        return user
    except JWTError as e:
        raise HTTPException(status_code=401, detail="Invalid token")

