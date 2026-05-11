from fastapi import APIRouter, Depends

from models.User import User
from core.dependencies import get_current_user, get_db
from schemas.User import UserInfoResponse
from service.user_service import UserService

router = APIRouter(prefix="/user", tags=["user"])

@router.get("/me")
async def get_user_info(user: User = Depends(get_current_user), db=Depends(get_db)) -> UserInfoResponse:
    service = UserService(db)
    user_info = await service.get_info(user)
    return user_info