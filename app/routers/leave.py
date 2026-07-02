from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.database import get_db
from app.auth import get_current_user
from app.models import User
from app.schemas import LeaveCreate
from app.models import LeaveRequest,User
from app.schemas import LeaveResponse


router = APIRouter()
@router.post("/apply_leave")
def apply_leave(leave:LeaveCreate,current_user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    new_leave=LeaveRequest( user_id=current_user.id,
    leave_type=leave.leave_type,
    start_date=leave.start_date,
    end_date=leave.end_date,
    reason=leave.reason)
    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)
    return{
        "message": "leave applied sucessfully"
    }
@router.get("/my-leaves",response_model=list[LeaveResponse])
def get_my_leaves(current_user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    leaves=db.query(LeaveRequest).filter(LeaveRequest.user_id==current_user.id).all()
    return leaves
@router.get("/manager/pending-leaves")
def get_pending_leaves(current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
    if current_user.role != "manager":
        raise HTTPException(status_code=403,detail="Access denied. Managers only.")
    pending_leaves = (db.query(LeaveRequest).join(User, LeaveRequest.user_id == User.id).filter(LeaveRequest.status == "Pending",User.department_id == current_user.department_id).all())
    return pending_leaves
@router.put("/leave/{leave_id}/approve")
def approve_leave(leave_id: int,current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
    if current_user.role != "manager":
        raise HTTPException(status_code=403,detail="Access denied. Managers only.")
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404,detail="Leave request not found.")
    employee = db.query(User).filter(User.id == leave.user_id).first()
    if employee.department_id != current_user.department_id:
        raise HTTPException(status_code=403,detail="You can only approve leaves from your own department.")
    if leave.status != "Pending":
        raise HTTPException(status_code=400,detail="Only pending leaves can be updated.")
    leave.status = "Approved"
    db.commit()
    db.refresh(leave)

    return {
        "message": "Leave approved successfully."
    }
@router.put("/leave/{leave_id}/reject")
def reject_leave(leave_id: int,current_user: User = Depends(get_current_user),db: Session = Depends(get_db)):
    if current_user.role != "manager":raise HTTPException(status_code=403,detail="Access denied. Managers only.")
    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404,detail="Leave not found")
    employee = db.query(User).filter(User.id == leave.user_id).first()
    if employee.department_id != current_user.department_id:
        raise HTTPException(status_code=403,detail="You can only reject leaves from your own department.")
    if leave.status != "Pending":
        raise HTTPException(status_code=400,detail="Only pending leaves can be updated.")
    leave.status = "Rejected"
    db.commit()
    db.refresh(leave)

    return {
        "message": "Leave rejected successfully"
    }
@router.delete("/leave/{leave_id}")
def cancel_leave(leave_id: int,current_user: User=Depends(get_current_user),db: Session=Depends(get_db)):
    leave=db.query(LeaveRequest).filter(LeaveRequest.id==leave_id).first()
    if not leave:
        raise HTTPException(status_code=404,detail="Leave not found")
    if leave.status != "Pending":
        raise HTTPException(status_code=400,detail="Only pending leaves can be cancelled.")
    if leave.user_id!=current_user.id:
        raise HTTPException(status_code=403,detail="you can only cancel your own leave")
    leave.status="Cancelled"
    db.commit()
    db.refresh(leave)
    return {
        "message": "leave Cancelled sucessfullty"
        }