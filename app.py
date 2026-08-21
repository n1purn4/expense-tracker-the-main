import streamlit as st
import pandas as pd

st.set_page_config(page_title="Expense Tracker", layout="wide")
st.title("💸 Expense Tracker")

# 1. Initialize Session State for Expenses
if "expenses" not in st.session_state:
    st.session_state.expenses = pd.DataFrame(
        columns=["Date", "Category", "Amount", "Description"]
    )

# 2. Sidebar / Controls: Add Expense
st.sidebar.header("Add New Expense")

with st.sidebar.form("expense_form", clear_on_submit=True):
    date = st.date_input("Date")
    category = st.selectbox(
        "Category", ["Food", "Transport", "Bills", "Shopping", "Entertainment", "Other"]
    )
    amount = st.number_input("Amount", min_value=0.0, step=0.01)
    description = st.text_input("Description")
    
    submitted = st.form_submit_button("Add Expense")
    
    if submitted and amount > 0:
        new_entry = pd.DataFrame({
            "Date": [date],
            "Category": [category],
            "Amount": [amount],
            "Description": [description]
        })
        st.session_state.expenses = pd.concat(
            [st.session_state.expenses, new_entry], ignore_index=True
        )
        st.sidebar.success("Expense added successfully!")

# 3. Sidebar / Controls: Reset Button
st.sidebar.markdown("---")
if st.sidebar.button("🚨 Reset All Expenses", type="primary"):
    # Clears expense state
    st.session_state.expenses = pd.DataFrame(
        columns=["Date", "Category", "Amount", "Description"]
    )
    st.rerun()

# 4. Main Dashboard Displays
total_expenses = st.session_state.expenses["Amount"].sum() if not st.session_state.expenses.empty else 0.0

st.metric("Total Expenses", f"${total_expenses:,.2f}")

st.subheader("Logged Expenses")
if not st.session_state.expenses.empty:
    st.dataframe(st.session_state.expenses, use_container_width=True)
    
    # Category Breakdown Chart
    st.subheader("Expenses by Category")
    category_summary = st.session_state.expenses.groupby("Category")["Amount"].sum()
    st.bar_chart(category_summary)
else:
    st.info("No expenses logged yet.")
