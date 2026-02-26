import streamlit as st
from sqlalchemy import create_engine, text
import pandas as pd
import requests
import plotly.express as px
import os

DB_URL = os.getenv("DB_PATH", "sqlite:///C:/Project/Software Project/auditguard.db")
engine = create_engine(DB_URL, connect_args={"check_same_thread": False})

st.set_page_config(
    page_title="AuditGuard AI",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family:'Inter',sans-serif;
    background:#0a0a0a;
    color:#f8fafc;
}

.stApp { background:#0a0a0a; }
[data-testid="stSidebar"] {
    background:#111;
    border-right:1px solid rgba(255,255,255,0.08);
}

.kpi-card {
    background:#161616;
    padding:24px;
    border-radius:12px;
    border:1px solid rgba(255,255,255,0.08);
}

.audit-card {
    background:#161616;
    padding:20px;
    border-radius:12px;
    border:1px solid rgba(255,255,255,0.08);
    margin-bottom:18px;
}

.status-badge {
    padding:4px 10px;
    border-radius:6px;
    font-size:12px;
    font-weight:600;
}

.pending { background:#f59e0b33; color:#fbbf24; }
.approved { background:#22c55e33; color:#22c55e; }
.rejected { background:#ef444433; color:#ef4444; }

.stButton>button {
    border-radius:8px;
    font-weight:600;
}
</style>
""", unsafe_allow_html=True)

# ---------- Ensure status column ----------
with engine.connect() as conn:
    try:
        conn.execute(text("ALTER TABLE expenses ADD COLUMN status TEXT DEFAULT 'pending'"))
    except:
        pass

# ---------- Helpers ----------

def get_kpis():
    vol = pd.read_sql("SELECT SUM(amount) FROM expenses", engine).iloc[0][0] or 0
    high = pd.read_sql("SELECT COUNT(*) FROM expenses WHERE risk_score >= 70", engine).iloc[0][0]
    total = pd.read_sql("SELECT COUNT(*) FROM expenses", engine).iloc[0][0]
    avg = pd.read_sql("SELECT AVG(risk_score) FROM expenses", engine).iloc[0][0] or 0
    return vol, high, total, avg

def update_status(expense_id, status):
    with engine.begin() as conn:
        conn.execute(
            text("UPDATE expenses SET status=:s WHERE id=:i"),
            {"s": status, "i": expense_id}
        )

# ---------- Session ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.role = None
    st.session_state.username = None

# ---------- Login ----------
if not st.session_state.logged_in:

    col1, col2, col3 = st.columns([1,1.2,1])

    with col2:
        st.markdown("<br><br>", unsafe_allow_html=True)
        st.markdown("<h1 style='text-align:center;'>🛡️ AuditGuard AI</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center;color:#94a3b8;'>Enterprise Fraud Detection Platform</p>", unsafe_allow_html=True)

        with st.form("login_form"):
            u = st.text_input("Username")
            p = st.text_input("Password", type="password")
            r = st.selectbox("Role", ["Employee", "Admin"])

            submit = st.form_submit_button("Sign In", use_container_width=True)

            if submit:
                if r == "Admin" and u == "admin" and p == "admin123":
                    st.session_state.logged_in = True
                    st.session_state.role = "Admin"
                    st.session_state.username = u
                    st.rerun()
                elif r == "Employee" and u.startswith("E-"):
                    st.session_state.logged_in = True
                    st.session_state.role = "Employee"
                    st.session_state.username = u
                    st.rerun()
                else:
                    st.error("Invalid credentials")

    st.stop()

# ---------- Sidebar ----------
st.sidebar.markdown(f"**User:** {st.session_state.username}")
st.sidebar.markdown(f"**Role:** {st.session_state.role}")

if st.session_state.role == "Admin":
    menu = st.sidebar.radio("Navigation",
                            ["Dashboard","Submit Claim","Audit Queue","Analytics"])
else:
    menu = st.sidebar.radio("Navigation",
                            ["Dashboard","Submit Claim","My Claims"])

if st.sidebar.button("Logout"):
    st.session_state.logged_in = False
    st.rerun()

st.title(menu)

# ---------- Dashboard ----------
if menu == "Dashboard":

    vol, high, total, avg = get_kpis()

    c1,c2,c3,c4 = st.columns(4)
    c1.markdown(f"<div class='kpi-card'><div>Total Volume</div><h2>${vol:,.0f}</h2></div>", unsafe_allow_html=True)
    c2.markdown(f"<div class='kpi-card'><div>High Risk</div><h2>{high}</h2></div>", unsafe_allow_html=True)
    c3.markdown(f"<div class='kpi-card'><div>Total Claims</div><h2>{total}</h2></div>", unsafe_allow_html=True)
    c4.markdown(f"<div class='kpi-card'><div>Average Risk</div><h2>{avg:.1f}</h2></div>", unsafe_allow_html=True)

    st.markdown("### Recent Activity")
    df = pd.read_sql("SELECT employee_id,merchant,amount,risk_score,status FROM expenses ORDER BY id DESC LIMIT 5", engine)
    if df.empty:
        st.info("No activity yet.")
    else:
        st.dataframe(df, use_container_width=True)

# ---------- Submit Claim ----------
elif menu == "Submit Claim":

    col1,col2 = st.columns(2)

    with col1:
        eid = st.text_input("Employee ID",
                            value=st.session_state.username if st.session_state.role=="Employee" else "")
        amt = st.number_input("Amount", min_value=0.0)
        mer = st.text_input("Merchant")

    with col2:
        cat = st.selectbox("Category", ["Travel","Meals","Supplies","Other"])
        dt = st.date_input("Expense Date")
        desc = st.text_area("Justification")

    if st.button("Submit for AI Analysis"):
        payload = {
            "employee_id": eid,
            "amount": amt,
            "merchant": mer,
            "category": cat,
            "description": desc,
            "expense_date": str(dt)
        }

        with st.spinner("Running Fraud Engine..."):
            try:
                API_URL = os.getenv("API_URL", "http://backend:8000")
                res = requests.post(f"{API_URL}/submit-expense", json=payload)
                if res.status_code == 200:
                    data = res.json()
                    st.success(f"Risk Score: {data['risk_score']}")
                else:
                    st.error("Backend Error")
            except:
                st.error("API Offline")

# ---------- My Claims ----------
elif menu == "My Claims":

    df = pd.read_sql(
        "SELECT merchant,amount,risk_score,status FROM expenses WHERE employee_id=:eid ORDER BY id DESC",
        engine,
        params={"eid": st.session_state.username}
    )

    if df.empty:
        st.info("No claims submitted.")
    else:
        for _, row in df.iterrows():
            st.markdown(f"""
            <div class='audit-card'>
                <strong>{row['merchant']}</strong> — ${row['amount']:,.2f}
                <br>Risk: {row['risk_score']}
                <br><span class='status-badge {row['status']}'>{row['status'].upper()}</span>
            </div>
            """, unsafe_allow_html=True)

# ---------- Audit Queue ----------
elif menu == "Audit Queue":

    if st.session_state.role != "Admin":
        st.warning("Access Denied")
        st.stop()

    min_r = st.slider("Minimum Risk", 0, 100, 70)

    df = pd.read_sql(
        "SELECT * FROM expenses WHERE risk_score>=:r AND status='pending' ORDER BY risk_score DESC",
        engine,
        params={"r": min_r}
    )

    if df.empty:
        st.success("No pending high-risk claims.")
    else:
        for idx,row in df.iterrows():
            st.markdown(f"""
            <div class='audit-card'>
                <strong>{row['merchant']}</strong> — ${row['amount']:,.2f}
                <br>{row['employee_id']} | Risk: {row['risk_score']}
                <br>{row['description']}
            </div>
            """, unsafe_allow_html=True)

            c1,c2 = st.columns(2)

            if c1.button("Approve", key=f"a{idx}"):
                update_status(row["id"],"approved")
                st.rerun()

            if c2.button("Reject", key=f"r{idx}"):
                update_status(row["id"],"rejected")
                st.rerun()

# ---------- Analytics ----------
elif menu == "Analytics":

    if st.session_state.role != "Admin":
        st.warning("Access Denied")
        st.stop()

    df = pd.read_sql("SELECT risk_score FROM expenses", engine)

    if df.empty:
        st.info("No data available.")
    else:
        fig = px.histogram(df, x="risk_score", color_discrete_sequence=["#3b82f6"])
        fig.update_layout(plot_bgcolor="rgba(0,0,0,0)",
                          paper_bgcolor="rgba(0,0,0,0)",
                          font_color="#94a3b8")
        st.plotly_chart(fig, use_container_width=True)