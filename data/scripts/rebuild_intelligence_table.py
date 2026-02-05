import pandas as pd
import numpy as np

df = pd.read_csv("auditguard_dataset_varied.csv")
df["expense_date"] = pd.to_datetime(df["expense_date"])

# Restore merchant
if "vendor_name" in df.columns:
    df["merchant"] = df["vendor_name"]
else:
    df["merchant"] = df["expense_description"].str.split(" ").str[0]

df["day_of_week"] = df["expense_date"].dt.day_name()
df["hour_of_day"] = df["expense_date"].dt.hour.fillna(np.random.randint(9, 19))
df["leading_digit"] = df["expense_amount-usd"].astype(str).str.replace(".", "").str.lstrip("0").str[0].astype(int)

df["risk_score"] = 0
df["flags"] = ""
df["trust_score"] = 100
df["is_auto_approved"] = True

df = df.sort_values("expense_date").reset_index(drop=True)
df.to_csv("auditguard_intelligence_table.csv", index=False)

print("Rebuilt intelligence table.")
