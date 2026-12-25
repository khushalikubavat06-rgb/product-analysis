
import streamlit as st
import pandas as pd
from dashboard import show_dashboard

# =====================================
# APPLICATION CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Weeklytics | Sales Intelligence",
    page_icon="🤎",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================
# LOAD EXCEL DATA
# =====================================

@st.cache_data
def load_data():
    df = pd.read_excel("weekly_sales_summary.xlsx")
    df.columns = df.columns.str.strip()

    required_columns = [
        "Product",
        "Day",
        "Sales (Units)",
        "Day Type"
    ]

    missing = [col for col in required_columns if col not in df.columns]

    if missing:
        st.error(f"Missing Excel columns: {missing}")
        st.stop()

    df["Sales (Units)"] = pd.to_numeric(
        df["Sales (Units)"], errors="coerce"
    )
    df = df.dropna(subset=["Sales (Units)"])

    return df


# =====================================
# START APPLICATION
# =====================================

df = load_data()

show_dashboard(df)
