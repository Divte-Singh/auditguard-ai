import pandas as pd

df = pd.read_csv("auditguard_intelligence_table.csv")

if "vendor_name" in df.columns:
    df["merchant"] = df["vendor_name"]
    df = df.drop(columns=["vendor_name"])

df.to_csv("auditguard_intelligence_table.csv", index=False)
print("Merchant column fixed.")
