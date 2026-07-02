from pydantic import BaseModel, EmailStr
from datetime import date,datetime

class UserCreate(BaseModel):
    employee_id: str
    name: str
    email: EmailStr
    password: str
    department_id: int
class UserLogin(BaseModel):
    email:EmailStr
    password:str
class LeaveCreate(BaseModel):
    leave_type:str
    start_date:date
    end_date:date
    reason:str
class LeaveResponse(BaseModel):
    id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: str
    status: str
    manager_comment: str | None = None
    applied_at: datetime

    class Config:
        from_attributes = True
