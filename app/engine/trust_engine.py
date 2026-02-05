import pandas as pd

df = pd.read_csv("auditguard_scored_table.csv").fillna("")

df["expense_date"] = pd.to_datetime(df["expense_date"])

trust_map = {}

for i, row in df.iterrows():
    emp = row["employee_id"]

    if emp not in trust_map:
        trust_map[emp] = 100

    trust = trust_map[emp]

    if "DUPLICATE" in row["flags"]:
        trust -= 20
    if "SPLIT" in row["flags"]:
        trust -= 15
    if "WEEKEND" in row["flags"]:
        trust -= 10

    if row["risk_score"] == 0:
        trust += 2

    trust = max(0, min(100, trust))
    trust_map[emp] = trust

    df.at[i, "trust_score"] = trust

df.to_csv("auditguard_final_table.csv", index=False)
print("Trust profiling completed.")
