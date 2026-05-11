from fastapi import APIRouter, Depends

from schemas.User import UserLogin, UserCreate, UserUpdate, UserResponse
from schemas.Token import TokenResponse
from service.auth_service import AuthService
from core.dependencies import get_db, get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
async def register(payload: UserCreate, db=Depends(get_db)) -> TokenResponse:
    service = AuthService(db)
    token = await service.register(payload)
    return token

@router.post("/login")
async def login(payload: UserLogin, db=Depends(get_db)) -> TokenResponse:
    service = AuthService(db)
    token = await service.login(payload)
    return token

@router.patch("/update_user")
async def update_user(payload: UserUpdate, db=Depends(get_db), user=Depends(get_current_user)) -> UserResponse:
    service = AuthService(db)
    updated_user = await service.update(payload, user)
    return updated_user