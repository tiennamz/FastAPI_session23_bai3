from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from middleware import get_me, check_admin
from database import get_db
from app.models.user_model import UserModel
from app.services.user_services import get_all_book_service, get_book_by_id_service
from app.services.admin_services import create_document_service, update_doc_service, delete_doc_service
from app.schemas.doc_schemas import CreateDocument, UpdateDocument


router = APIRouter(prefix='/resources', tags=['Resources'])


@router.get('/')
def get_all_book(db: Session = Depends(get_db),
                user: UserModel = Depends(get_me)
                ):
    docs = get_all_book_service(db)
    
    return docs

@router.get('/{id}')
def get_book_by_id(
    id: int,
    db: Session = Depends(get_db),
    user: UserModel = Depends(get_me)
):
    doc = get_book_by_id_service(id, db)
    
    return doc

@router.post('/')
def create_document(new_doc: CreateDocument, db: Session = Depends(get_db), user: UserModel= Depends(check_admin)):
    doc = create_document_service(new_doc, db)
    
    return doc

@router.patch('/{resource_id}/publish')
def update_doc(resource_id: int, upd_doc: UpdateDocument, db: Session =Depends(get_db), user: UserModel = Depends(check_admin)):
    doc = update_doc_service(resource_id, upd_doc, db)
    
    return doc

@router.delete('/{resource_id}')
def delete_doc(resource_id: int, db: Session =Depends(get_db), user: UserModel =Depends(check_admin)):
    doc = delete_doc_service(resource_id, db)
    
    return doc

