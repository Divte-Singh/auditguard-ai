import streamlit as st
from sqlalchemy import create_engine, text
import pandas as pd
import requests
import plotly.express as px
import os

# ================= CONFIG =================

API_URL = os.getenv("API_URL", "http://backend:8000")
DB_URL = os.getenv("DB_PATH", "sqlite:///auditguard.db")

engine = create_engine(DB_URL, connect_args={"check_same_thread": False})

st.set_page_config(page_title="AuditGuard AI", layout="wide")

# ================= AUTH =================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.username = None

if not st.session_state.logged_in:
    st.title("🛡️ AuditGuard AI")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Admin", "Employee"])

    if st.button("Login"):
        if role == "Admin" and username == "admin" and password == "admin123":
            st.session_state.logged_in = True
            st.session_state.role = "Admin"
            st.session_state.username = username
            st.rerun()
        elif role == "Employee" and username.startswith("E-"):
            st.session_state.logged_in = True
            st.session_state.role = "Employee"
            st.session_state.username = username
            st.rerun()
        else:
            st.error("Invalid credentials")

    st.stop()

# ================= SIDEBAR =================

st.sidebar.title("Navigation")
st.sidebar.write(f"User: {st.session_state.username}")
st.sidebar.write(f"Role: {st.session_state.role}")

if st.session_state.role == "Admin":
    menu = st.sidebar.radio(
        "",
        ["Dashboard", "Submit Claim", "Audit Queue", "Analytics"]
    )
else:
    menu = st.sidebar.radio(
        "",
        ["Dashboard", "Submit Claim", "My Claims"]
    )

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.title(menu)

# ================= DASHBOARD =================

if menu == "Dashboard":

    try:
        total = pd.read_sql("SELECT COUNT(*) as c FROM expenses", engine).iloc[0]["c"]
        high = pd.read_sql("SELECT COUNT(*) as c FROM expenses WHERE risk_score >= 70", engine).iloc[0]["c"]
        avg = pd.read_sql("SELECT AVG(risk_score) as c FROM expenses", engine).iloc[0]["c"] or 0
    except:
        total, high, avg = 0, 0, 0

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Claims", total)
    col2.metric("High Risk Claims", high)
    col3.metric("Average Risk Score", round(avg, 2))

    st.subheader("Recent Activity")

    df = pd.read_sql(
        "SELECT employee_id, merchant, amount, risk_score FROM expenses ORDER BY id DESC LIMIT 5",
        engine
    )

    if df.empty:
        st.info("No claims submitted yet.")
    else:
        st.dataframe(df, use_container_width=True)

# ================= SUBMIT CLAIM =================

elif menu == "Submit Claim":

    employee_id = (
        st.session_state.username
        if st.session_state.role == "Employee"
        else st.text_input("Employee ID")
    )

    amount = st.number_input("Amount", min_value=0.0)
    merchant = st.text_input("Merchant")
    category = st.selectbox("Category", ["Travel", "Meals", "Supplies", "Other"])
    description = st.text_area("Description")
    expense_date = st.date_input("Expense Date")

    if st.button("Submit"):
        payload = {
            "employee_id": employee_id,
            "amount": amount,
            "merchant": merchant,
            "category": category,
            "description": description,
            "expense_date": str(expense_date)
        }

        try:
            res = requests.post(f"{API_URL}/submit-expense", json=payload)
            if res.status_code == 200:
                data = res.json()
                st.success(f"Risk Score: {data['risk_score']}")
            else:
                st.error("Backend Error")
        except:
            st.error("API not reachable")

# ================= MY CLAIMS =================

elif menu == "My Claims":

    df = pd.read_sql(
        "SELECT merchant, amount, risk_score, status FROM expenses WHERE employee_id = :eid ORDER BY id DESC",
        engine,
        params={"eid": st.session_state.username}
    )

    if df.empty:
        st.info("No claims found.")
    else:
        st.dataframe(df, use_container_width=True)

# ================= AUDIT QUEUE =================

elif menu == "Audit Queue":

    if st.session_state.role != "Admin":
        st.warning("Access Denied")
        st.stop()

    min_risk = st.slider("Minimum Risk Score", 0, 100, 70)

    df = pd.read_sql(
        "SELECT * FROM expenses WHERE risk_score >= :r AND status='pending' ORDER BY risk_score DESC",
        engine,
        params={"r": min_risk}
    )

    if df.empty:
        st.success("No high-risk claims.")
    else:
        for _, row in df.iterrows():
            st.write("---")
            st.write(f"Merchant: {row['merchant']}")
            st.write(f"Employee: {row['employee_id']}")
            st.write(f"Amount: {row['amount']}")
            st.write(f"Risk Score: {row['risk_score']}")
            st.write(f"Description: {row['description']}")

            col1, col2 = st.columns(2)

            if col1.button("Approve", key=f"a{row['id']}"):
                with engine.begin() as conn:
                    conn.execute(
                        text("UPDATE expenses SET status='approved' WHERE id=:id"),
                        {"id": row["id"]}
                    )
                st.rerun()

            if col2.button("Reject", key=f"r{row['id']}"):
                with engine.begin() as conn:
                    conn.execute(
                        text("UPDATE expenses SET status='rejected' WHERE id=:id"),
                        {"id": row["id"]}
                    )
                st.rerun()

# ================= ANALYTICS =================

elif menu == "Analytics":

    if st.session_state.role != "Admin":
        st.warning("Access Denied")
        st.stop()

    df = pd.read_sql("SELECT risk_score FROM expenses", engine)

    if df.empty:
        st.info("No data available.")
    else:
        fig = px.histogram(df, x="risk_score", nbins=20, title="Risk Score Distribution")
        st.plotly_chart(fig, use_container_width=True)