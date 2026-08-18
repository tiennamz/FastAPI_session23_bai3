from sqlalchemy.orm import Session
from middleware import get_me
from fastapi import FastAPI, Depends, status, HTTPException
from app.models.user_model import UserModel
from app.models.doc_model import Document


def get_all_book_service(db: Session):
        
    docs = db.query(Document).filter(Document.is_published == True).all()
    
    return docs
        
        
def get_book_by_id_service(id: int, db: Session):
    doc = db.query(Document).filter(Document.is_published == True, Document.id == id).first()
    
    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Document not found'
        )
    
    return doc