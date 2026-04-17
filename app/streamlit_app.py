import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from datetime import date

from src.auth import create_user, login_user
from src.db_operations import insert_expense, fetch_data
from src.preprocessing import preprocess
from src.analysis import category_summary
from src.budget import category_budget_check
from src.score import calculate_score
from src.report import generate_report

# -------- SESSION INIT --------
if 'user' not in st.session_state:
    st.session_state['user'] = None

if 'report_ready' not in st.session_state:
    st.session_state['report_ready'] = False

# -------- LOGIN SYSTEM --------
st.sidebar.title("Login / Signup")

username = st.sidebar.text_input("Username")
password = st.sidebar.text_input("Password", type="password")

if st.sidebar.button("Signup"):
    if create_user(username, password):
        st.sidebar.success("User created!")
    else:
        st.sidebar.error("User already exists")

if st.sidebar.button("Login"):
    user = login_user(username, password)

    if user:
        st.session_state['user'] = username
        st.sidebar.success("Logged in!")
    else:
        st.sidebar.error("Invalid credentials")

# -------- STOP IF NOT LOGGED IN --------
if not st.session_state['user']:
    st.warning("Please login to continue")
    st.stop()

user = st.session_state['user']

# -------- LOGOUT --------
if st.sidebar.button("Logout"):
    st.session_state['user'] = None
    st.session_state['report_ready'] = False
    st.rerun()

# -------- MAIN APP --------
st.title(f"💰 Expense Tracker - {user}")

# -------- INPUT --------
st.subheader("Add Expense")

category = st.selectbox(
    "Category",
    [
        "Food", "Transport", "Shopping",
        "Bills", "Entertainment",
        "Gym", "Gym Membership", "Supplements", "Equipment"
    ]
)

amount = st.number_input("Amount", min_value=0)
payment_mode = st.selectbox("Payment Mode", ["UPI", "Cash", "Card"])

if st.button("Add Expense"):
    insert_expense(user, date.today(), category, amount, payment_mode)
    st.success("Expense Added!")

# -------- LOAD DATA --------
df = fetch_data(user)

if df.empty:
    st.info("No data yet. Start adding expenses.")
    st.stop()

df = preprocess(df)

# -------- SHOW DATA --------
st.subheader("All Expenses")
st.dataframe(df)

# -------- CATEGORY CHART --------
st.subheader("Category-wise Spending")
st.bar_chart(category_summary(df))

# -------- SCORE --------
st.subheader("Spending Score")
score = calculate_score(df)
st.write(f"💳 Your Score: {score}/100")

# -------- BUDGET --------
st.subheader("Budget Alerts")

budgets = {
    "Food": 5000,
    "Shopping": 7000,
    "Gym": 3000
}

alerts = category_budget_check(df, budgets)

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success("All budgets are within limits ✅")

# -------- REPORT --------
st.subheader("Download Report")

if st.button("Generate Report"):
    generate_report("report.pdf", user, score, df)
    st.session_state['report_ready'] = True
    st.success("Report Generated!")

if st.session_state['report_ready']:
    with open("report.pdf", "rb") as file:
        st.download_button(
            label="Download Report",
            data=file,
            file_name="expense_report.pdf",
            mime="application/pdf"
        )