import pandas as pd
from datetime import datetime
from app.db.models import Employee, Expense
from app.db.database import SessionLocal

db = SessionLocal()

CSV_PATH = "data/auditguard_final_table_fixed2.csv"

df = pd.read_csv(CSV_PATH)

print("Seeding employees...")
employees = df[["employee_id","employee_name","department","trust_score"]].drop_duplicates()

for _, r in employees.iterrows():
    if not db.query(Employee).filter(Employee.employee_id == r.employee_id).first():
        db.add(Employee(
            employee_id=r.employee_id,
            name=r.employee_name,
            department=r.department,
            trust_score=int(r.trust_score)
        ))

db.commit()
print("Employees seeded.")

print("Seeding expenses...")
for _, r in df.iterrows():
    db.add(Expense(
        employee_id=r.employee_id,
        amount=float(r["expense_amount-usd"]),
        merchant=r.merchant,
        category=r.expense_category,
        description=r.expense_description,
        expense_date=datetime.fromisoformat(str(r.expense_date)),
        risk_score=int(r.risk_score),
        flags=str(r.flags),
        is_auto_approved=int(r.is_auto_approved)
    ))

db.commit()
db.close()
print("Database seeded successfully.")
