from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

DB_URL = os.getenv('DB_URL')

Base = declarative_base()

engine = create_engine(DB_URL)

LocalSeesion = sessionmaker(
    bind=engine,
    autoflush=False,
    expire_on_commit=False
)

def get_db():
    db  = LocalSeesion()
    try: 
        yield db
    finally:
        db.close()
    