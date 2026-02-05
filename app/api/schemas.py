from pydantic import BaseModel
from datetime import date

class ExpenseIn(BaseModel):
    employee_id: str
    amount: float
    merchant: str
    category: str
    description: str
    expense_date: date
