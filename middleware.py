from fastapi import HTTPException, status, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session
from database import get_db
from security import decode_access_token
from app.models.user_model import UserModel



securiy = HTTPBearer()

def get_me(
    cred: HTTPAuthorizationCredentials = Depends(securiy),
    db: Session = Depends(get_db)
):
    token = cred.credentials
    
    payload = decode_access_token(token)
    
    if payload == 'Token exp':
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='The token has expired.'
        )
    elif payload == 'Token invalid':
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='The token incorrect.'
        )
        
    user = db.query(UserModel).filter(UserModel.username == payload.get('sub')).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='User not found'
        )
    
    return user

def check_admin(user: UserModel = Depends(get_me)):
    if user.role != 'admin':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail='Only admin can accept'
        )
        
    return user