from pydantic import BaseModel  
from enum import Enum

class RoleEnum(str, Enum):
    admin= 'admin'
    user= 'user'


class RegisterSchema(BaseModel):
    username: str
    password: str
    role: RoleEnum
    
class LoginSchema(BaseModel):
    username: str
    password: str
    
class ResponseSchema(BaseModel):
    username: str
    role: str
    