import streamlit as st
from sqlalchemy import create_engine
import pandas as pd
import requests

engine = create_engine(
    "sqlite:///C:/Project/Software Project/auditguard.db",
    connect_args={"check_same_thread": False}
)


st.set_page_config(page_title="AuditGuard AI", layout="wide")
st.title("AuditGuard Fraud Control Center")

menu = st.sidebar.radio("Navigation", ["Submit Expense", "Employee Profile", "Audit Queue"])


# ====================== SUBMIT ======================

if menu == "Submit Expense":
    st.header("Submit New Expense")

    with st.form("submit"):
        emp = st.text_input("Employee ID")
        amt = st.number_input("Amount", min_value=1.0)
        mer = st.text_input("Merchant")
        cat = st.selectbox("Category", ["Meals","Travel","Office Supplies","Entertainment","Training","Other"])
        desc = st.text_area("Description")
        date = st.date_input("Expense Date")
        submit = st.form_submit_button("Submit")

    if submit:
        payload = {
            "employee_id": emp,
            "amount": float(amt),
            "merchant": mer,
            "category": cat,
            "description": desc,
            "expense_date": str(date)
        }

        r = requests.post("http://127.0.0.1:8000/submit-expense", json=payload)

        if r.status_code == 200:
            res = r.json()
            st.success("Expense Submitted")
            st.metric("Risk Score", res["risk_score"])
            st.metric("Auto Approved", "Yes" if res["auto_approved"] else "No")
            st.write("Flags:", res["flags"])
        else:
            st.error("API Error")


# ====================== PROFILE ======================

elif menu == "Employee Profile":
    st.header("Employee Fraud Profile")

    emp = st.text_input("Enter Employee ID")

    if emp:
        df = pd.read_sql(
            "SELECT * FROM expenses WHERE employee_id = :eid ORDER BY expense_date DESC",
            engine,
            params={"eid": emp}
        )

        if df.empty:
            st.warning("No records found")
        else:
            st.dataframe(df)

            st.metric("Total Claims", len(df))
            st.metric("Flagged Claims", len(df[df["risk_score"] > 0]))
            st.metric("Highest Risk", int(df["risk_score"].max()))
            st.metric("Average Risk", round(df["risk_score"].mean(), 1))


# ====================== AUDIT QUEUE ======================

else:
    st.header("High Risk Audit Queue")

    df = pd.read_sql(
        "SELECT * FROM expenses WHERE risk_score >= 50 ORDER BY risk_score DESC LIMIT 50",
        engine
    )

    if df.empty:
        st.info("No high risk expenses right now")
    else:
        st.dataframe(df)
