from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.user import UserCreate, UserResponse
from app.services.user import UserService

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post(
    "/",
    response_model = UserResponse,
    status_code = status.HTTP_201_CREATED
)
async def create_user(
    payload: UserCreate,
    db : Annotated[AsyncSession, Depends(get_db)]
) :
    service = UserService(db)

    try:
        return await service.create_user(payload)
    except ValueError as e:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail = str(e)
        ) from e