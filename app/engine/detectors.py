import pandas as pd
from datetime import timedelta

# Weekend policy violation
def check_weekend(expense_date):
    return expense_date.weekday() >= 5


# Duplicate receipt detection
def check_duplicate(current, history):
    matches = history[
        (history["employee_id"] == current["employee_id"]) &
        (history["merchant"] == current["merchant"]) &
        (abs(history["expense_amount-usd"] - current["expense_amount-usd"]) <= 0.5)
    ]
    return len(matches) > 0


# Split transaction detection
def check_split(current, history):
    window = history[
        (history["employee_id"] == current["employee_id"]) &
        (history["merchant"] == current["merchant"]) &
        (abs(history["expense_amount-usd"] - current["expense_amount-usd"]) <= 2) &
        (abs((history["expense_date"] - current["expense_date"]).dt.total_seconds()) <= 600)
    ]
    return len(window) > 0
