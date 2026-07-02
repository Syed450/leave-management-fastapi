from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import UserCreate
from app.models import User
from app.utils import hash_password,verify_password
from app.schemas import UserCreate,UserLogin
from app.auth import create_access_token
from fastapi.security import OAuth2PasswordRequestForm
from fastapi import HTTPException
router=APIRouter()
@router.post("/register")
def register(user:UserCreate,db:Session=Depends(get_db)):
    existing_user=db.query(User).filter(User.email==user.email).first()
    if existing_user:
        raise HTTPException(status_code=400,detail="Email already exists")
    if not user.email.endswith("@company.com"):
        raise HTTPException(status_code=400,detail="Please register using your company email.")
    new_user=User(
        employee_id=user.employee_id,
        name=user.name,
        email=user.email,
        password=hash_password(user.password),
        role="employee",
        department_id=user.department_id
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return{
        "message": "Employee registered successfully"
    }
@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    existing_user = db.query(User).filter(User.email == form_data.username).first()
    if not existing_user:
        raise HTTPException(status_code=401,detail="Invalid email or password")
    if not verify_password(form_data.password,existing_user.password):
        raise HTTPException(status_code=401,detail="Invalid email or password")
    token = create_access_token({"user_id": existing_user.id,"role": existing_user.role})
    return{
        "access_token": token,
        "token_type": "bearer"  
    }