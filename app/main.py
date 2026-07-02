from fastapi import FastAPI
from app.routers.auth import router
from app.database import engine
from app.models import base
from app.routers import auth,leave
base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(auth.router)
app.include_router(leave.router)
@app.get("/")
def home():
    return {"message": "Welcome to Leave Management System"}
