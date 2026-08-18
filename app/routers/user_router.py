from middleware import get_me
from fastapi import APIRouter, Depends
from app.models.user_model import UserModel
from app.schemas.auth_schemas import ResponseSchema
from app.services.user_services import get_all_book_service
from sqlalchemy.orm import Session
from database import get_db


router = APIRouter(prefix='/user', tags=['User'])

@router.get('/me', response_model=ResponseSchema)
def get_profile(user: UserModel = Depends(get_me)):
    return user

