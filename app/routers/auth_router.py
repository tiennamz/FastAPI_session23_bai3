from fastapi import APIRouter, HTTPException, status, Depends
from app.services.auth_services import register_service, login_service
from app.schemas.auth_schemas import RegisterSchema, ResponseSchema, LoginSchema
from sqlalchemy.orm import Session
from database import get_db

router = APIRouter(prefix='/auth', tags=['Auth'])

@router.post('/register', response_model=ResponseSchema)
def register(user: RegisterSchema, db: Session =  Depends(get_db)):
    user = register_service(user, db)        
    return user

@router.post('/login')
def login(user: LoginSchema, db: Session = Depends(get_db)):
    user = login_service(user, db)
    
    return user
