from fastapi import FastAPI
from database import Base, engine
from app.routers.auth_router import router as auth_router
from app.routers.user_router import router as user_router
from app.routers.resource_router import router as resource_router


app = FastAPI()

Base.metadata.create_all(bind=engine)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(resource_router)



