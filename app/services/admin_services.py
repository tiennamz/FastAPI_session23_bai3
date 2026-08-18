from sqlalchemy.orm import Session
from middleware import get_me
from fastapi import FastAPI, Depends, status, HTTPException
from app.models.user_model import UserModel
from app.models.doc_model import Document
from app.schemas.doc_schemas import CreateDocument, UpdateDocument

def create_document_service(new_doc: CreateDocument, db: Session):
    doc = Document(**new_doc.model_dump())
    
    existed_title = db.query(Document).filter(Document.title == new_doc.title).first()
    
    if existed_title:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='Tittle is existed'
        )
    
    existed_author = db.query(UserModel).filter(new_doc.created_by == UserModel.username).first()
        
    if not existed_author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Not found author'
        )
    
        
    db.add(doc)
    db.commit()
    db.refresh(doc)
    
    return doc

def update_doc_service(id: int, upd_doc: UpdateDocument, db: Session):
    doc = db.query(Document).filter(Document.id == id).first()

    existed_author = db.query(UserModel).filter(upd_doc.created_by == UserModel.username).first()
    
    if not existed_author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Not found author'
        )
        

    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Not found book'
        )
    
    
    for key, value in upd_doc.model_dump(exclude_unset=True).items():
        setattr(doc, key,value)
        
    db.commit()
    db.refresh(doc)
    
    return doc

def delete_doc_service(id: int, db: Session):
    doc = db.query(Document).filter(Document.id == id).first()
    
    if not doc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Not found book'
        )
        
    db.delete(doc)
    db.commit()
    
    return doc