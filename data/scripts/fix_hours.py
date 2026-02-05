import pandas as pd
import numpy as np

df = pd.read_csv("auditguard_final_table.csv")
df["expense_date"] = pd.to_datetime(df["expense_date"])

# Generate realistic business hours 9 AM – 7 PM
df["hour_of_day"] = np.random.randint(9, 20, size=len(df))

df.to_csv("auditguard_final_table.csv", index=False)
print("Business hour times injected.")
