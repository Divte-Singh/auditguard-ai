import pandas as pd
from detectors import check_weekend, check_duplicate, check_split
from scorer import calculate_risk

df = pd.read_csv("auditguard_intelligence_table.csv")
df["expense_date"] = pd.to_datetime(df["expense_date"])

results = []

for i, row in df.iterrows():
    history = df.iloc[:i]

    flags = []

    if check_weekend(row["expense_date"]):
        flags.append("WEEKEND")

    if check_duplicate(row, history):
        flags.append("DUPLICATE")

    if check_split(row, history):
        flags.append("SPLIT")

    risk = calculate_risk(flags)

    df.at[i, "flags"] = str(",".join(flags))

    df.at[i, "risk_score"] = risk
    df.at[i, "is_auto_approved"] = risk < 20

df.to_csv("auditguard_scored_table.csv", index=False)

print("Fraud scoring completed.")
