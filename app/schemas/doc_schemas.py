from pydantic import BaseModel
from typing import Optional


class CreateDocument(BaseModel):
    title: str
    description: str
    url: str
    is_published: bool
    created_by: str
    

class UpdateDocument(BaseModel):
    title: Optional[str]
    description: Optional[str]
    url: Optional[str]
    is_published: Optional[bool]
    created_by: Optional[str]