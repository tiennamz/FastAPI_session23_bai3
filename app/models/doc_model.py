from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base 

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(String(500), nullable=True)
    url = Column(String(255), nullable=False)
    is_published = Column(Boolean, default=True)

    created_by = Column(String(50), ForeignKey("users.username"), nullable=False)

    creator = relationship("UserModel", back_populates="documents")
        