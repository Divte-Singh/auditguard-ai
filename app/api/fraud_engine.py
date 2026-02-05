from app.db.models import Expense
from datetime import datetime

def analyze_and_store(db, expense: Expense):
    flags = []
    risk = 0

    if expense.amount >= 1000:
        flags.append("HIGH_AMOUNT")
        risk += 40

    if expense.expense_date.weekday() >= 5:
        flags.append("WEEKEND")
        risk += 20

    if expense.amount % 10 == 0:
        flags.append("ROUND_AMOUNT")
        risk += 20

    expense.risk_score = risk
    expense.flags = ",".join(flags)
    expense.is_auto_approved = 1 if risk < 50 else 0

    db.add(expense)
    db.commit()
    db.refresh(expense)

    return expense
