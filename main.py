import json
import os

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="My Finance Dashboard", page_icon="💰", layout="wide")

CATEGORY_FILE = "categories.json"
CURRENCY = "CAD"  

def load_categories():
    if os.path.exists(CATEGORY_FILE):
        with open(CATEGORY_FILE, "r") as f:
            return json.load(f)
    return {"Uncategorized": []}


def save_categories():
    with open(CATEGORY_FILE, "w") as f:
        json.dump(st.session_state.categories, f, indent=2)


if "categories" not in st.session_state:
    st.session_state.categories = load_categories()
    
def categorize_transactions(df):
    df["Category"] = "Uncategorized"
    for category, keywords in st.session_state.categories.items():
        if category == "Uncategorized" or not keywords:
            continue
        lowered = [k.lower().strip() for k in keywords]
        for idx, row in df.iterrows():
            details = str(row["Details"]).lower().strip()
            if details in lowered:
                df.at[idx, "Category"] = category
    return df


def load_transactions(file):
    try:
        df = pd.read_csv(file)
        df.columns = [col.strip() for col in df.columns]
        df["Amount"] = df["Amount"].astype(str).str.replace(",", "").astype(float)
        df["Date"] = pd.to_datetime(df["Date"], format="%d %b %Y")
        return categorize_transactions(df)
    except Exception as e:
        st.error(f"Error processing file: {e}")
        return None


def add_keyword_to_category(category, keyword):
    keyword = keyword.strip()
    if keyword and keyword not in st.session_state.categories[category]:
        st.session_state.categories[category].append(keyword)
        save_categories()
        return True
    return False

def main():
    st.title("My Finance Dashboard")

    uploaded_file = st.file_uploader("Upload your transaction CSV file", type=["csv"])
    if uploaded_file is None:
        st.info("Upload a CSV to get started.")
        return

    df = load_transactions(uploaded_file)
    if df is None:
        return

    debits_df = df[df["Debit/Credit"] == "Debit"].copy()
    credits_df = df[df["Debit/Credit"] == "Credit"].copy()
    st.session_state.debits_df = debits_df.copy()

    tab1, tab2 = st.tabs(["Expenses (Debits)", "Payments (Credits)"])

    with tab1:
        new_category = st.text_input("New Category Name")
        if st.button("Add Category") and new_category:
            if new_category not in st.session_state.categories:
                st.session_state.categories[new_category] = []
                save_categories()
                st.rerun()

        st.subheader("Your Expenses")
        edited_df = st.data_editor(
            st.session_state.debits_df[["Date", "Details", "Amount", "Category"]],
            column_config={
                "Date": st.column_config.DateColumn("Date", format="DD/MM/YYYY"),
                "Amount": st.column_config.NumberColumn("Amount", format=f"%.2f {CURRENCY}"),
                "Category": st.column_config.SelectboxColumn(
                    "Category", options=list(st.session_state.categories.keys())
                ),
            },
            hide_index=True,
            width="stretch",
            key="category_editor",
        )

        if st.button("Apply Changes", type="primary"):
            for idx, row in edited_df.iterrows():
                new_cat = row["Category"]
                if new_cat == st.session_state.debits_df.at[idx, "Category"]:
                    continue
                st.session_state.debits_df.at[idx, "Category"] = new_cat
                add_keyword_to_category(new_cat, row["Details"])
            st.rerun()

        st.subheader("Expense Summary")
        totals = (
            st.session_state.debits_df.groupby("Category")["Amount"]
            .sum()
            .reset_index()
            .sort_values("Amount", ascending=False)
        )
        st.dataframe(
            totals,
            column_config={"Amount": st.column_config.NumberColumn("Amount", format=f"%.2f {CURRENCY}")},
            hide_index=True,
            width="stretch",
        )
        fig = px.pie(totals, values="Amount", names="Category", title="Expenses by Category")
        st.plotly_chart(fig, width="stretch")

    with tab2:
        st.subheader("Payments Summary")
        st.metric("Total Payments", f"{credits_df['Amount'].sum():,.2f} {CURRENCY}")
        st.dataframe(credits_df, hide_index=True, width="stretch")


main()

