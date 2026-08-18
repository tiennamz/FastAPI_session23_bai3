from sqlalchemy.orm import Session
from app.schemas.auth_schemas import RegisterSchema, LoginSchema
from security import handle_hash_password, verify_password, create_access_token
from app.models.user_model import UserModel
from fastapi import status, HTTPException

def register_service(new_user: RegisterSchema, db: Session):
    existed_student = db.query(UserModel).filter(UserModel.username == new_user.username).first()
    
    if existed_student:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail='Username existed'
        )
    
    user = UserModel(
        username= new_user.username,
        password= handle_hash_password(new_user.password),
        role= new_user.role
    )
    
    db.add(user)
    db.commit()
    db.refresh(user)
    
    return user

def login_service(user: LoginSchema, db: Session):
    user_db = db.query(UserModel).filter(UserModel.username == user.username).first()
    
    if not user_db or not verify_password(user.password, user_db.password ):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail='Username or passwoed incorrect'
        )
        
    return {
        'access_token': create_access_token({
            'sub': user.username,
            'role': user_db.role,
            'exp': 30
        }),
        'token_type': 'Bearer'
    }
    
    
    