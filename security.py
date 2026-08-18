import bcrypt
import jwt
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone



load_dotenv()
SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')


def handle_hash_password(password: str):
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password.encode(), salt)
    
    return hashed_password.decode()

def verify_password(password: str, hash_password: str):
    return bcrypt.checkpw(password.encode(), hash_password.encode())

def create_access_token(data: dict):
    payload = data.copy()
    
    expire_time = datetime.now(timezone.utc) + timedelta(minutes=30)
    
    payload.update({
        'exp': expire_time
    })
    
    token = jwt.encode(
        payload,
        SECRET_KEY,
        ALGORITHM
    )
    return token

def decode_access_token(token: str):

        
    try: 
        return jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
    except jwt.ExpiredSignatureError:
        return 'Token exp'
    
    except jwt.PyJWTError:
        return 'Token invalid'
        

