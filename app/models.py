from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from sqlalchemy import Enum
from sqlalchemy import Boolean
from datetime import datetime
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Text
from sqlalchemy import Date
base=declarative_base()
class Department(base):
    __tablename__="department"
    id=Column(Integer,primary_key=True)
    name=Column(String(100),unique=True,nullable=False)
class User(base):
    __tablename__="users"
    id=Column(Integer,autoincrement=True,primary_key=True)
    employee_id=Column(String(20),unique=True,nullable=False)
    name=Column(String(100),nullable=False)
    email=Column(String(100),unique=True,nullable=False)
    password=Column(String(255),nullable=False)
    role = Column(Enum("employee", "manager", "admin"),nullable=False)
    department_id = Column(Integer,ForeignKey("department.id"),nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
class LeaveRequest(base):
    __tablename__ = "leave_requests"

    id = Column(Integer, autoincrement=True, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    leave_type = Column(Enum('Casual', 'Sick', 'Vacation', 'Emergency'), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    reason = Column(Text, nullable=False)
    status = Column(Enum('Pending', 'Approved', 'Rejected','Cancelled'), default='Pending')
    manager_comment = Column(Text, nullable=True)
    applied_at = Column(DateTime, default=datetime.utcnow)
