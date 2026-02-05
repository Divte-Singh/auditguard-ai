from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Expense, Employee
from app.api.schemas import ExpenseIn
from app.api.fraud_engine import analyze_and_store

app = FastAPI(title="AuditGuard AI API")


# ====================== HEALTH ======================

@app.get("/")
def root():
    return {"status": "AuditGuard API running"}


# ====================== ADD EMPLOYEE ======================

@app.post("/add-employee")
def add_employee(emp_id: str, name: str, department: str, db: Session = Depends(get_db)):
    if db.query(Employee).filter(Employee.employee_id == emp_id).first():
        return {"error": "Employee already exists"}

    e = Employee(
        employee_id=emp_id,
        name=name,
        department=department,
        trust_score=100
    )
    db.add(e)
    db.commit()
    return {"status": "employee added"}


# ====================== SUBMIT EXPENSE ======================

@app.post("/submit-expense")
def submit_expense(expense: ExpenseIn, db: Session = Depends(get_db)):
    new_expense = Expense(**expense.dict())
    result = analyze_and_store(db, new_expense)

    return {
        "status": "submitted",
        "risk_score": result.risk_score,
        "flags": result.flags,
        "auto_approved": result.is_auto_approved
    }


# ====================== AUDIT QUEUE ======================

@app.get("/audit-queue")
def audit_queue(db: Session = Depends(get_db)):
    return (
        db.query(Expense)
        .filter(Expense.risk_score >= 50)
        .order_by(Expense.risk_score.desc())
        .limit(50)
        .all()
    )


# ====================== EMPLOYEE PROFILE ======================

@app.get("/employee/{emp_id}")
def employee_profile(emp_id: str, db: Session = Depends(get_db)):
    expenses = db.query(Expense).filter(Expense.employee_id == emp_id).all()
    employee = db.query(Employee).filter(Employee.employee_id == emp_id).first()

    if not employee:
        return {"error": "Employee not found"}

    return {
        "employee_id": emp_id,
        "trust_score": employee.trust_score,
        "total_claims": len(expenses),
        "flagged_claims": len([e for e in expenses if e.risk_score > 0])
    }
