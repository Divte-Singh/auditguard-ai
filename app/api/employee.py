from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import Employee

router = APIRouter()

@router.post("/add-employee")
def add_employee(emp_id: str, name: str, department: str, db: Session = Depends(get_db)):
    e = Employee(
        employee_id=emp_id,
        name=name,
        department=department,
        trust_score=100
    )
    db.add(e)
    db.commit()
    return {"status": "employee added"}
