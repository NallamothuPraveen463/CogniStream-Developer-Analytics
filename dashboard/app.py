
import streamlit as st
import pandas as pd
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="CogniStream Developer Analytics",
    page_icon="📊",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "dataset/expanded_developer_activity.csv"

# Dashboard title
st.title("📊 CogniStream Developer Analytics")
st.markdown(
    "Developer Productivity, Flow State and Cognitive Load Analysis"
)

# Sidebar
st.sidebar.title("Dashboard Filters")

# CSV Upload
st.sidebar.header("Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload Developer Activity CSV",
    type=["csv"],
    key="csv_upload"
)

# Load dataset
try:
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
       # st.sidebar.success("Dataset uploaded successfully!")
    else:
        df = pd.read_csv(DATA_PATH)
        st.sidebar.info("Using default sample dataset")

except Exception as e:
    st.error(f"Unable to read dataset: {e}")
    st.stop()

# Required columns
required_columns = [
    "developer_id",
    "date",
    "coding_hours",
    "commits",
    "meetings_hours",
    "interruptions",
    "focus_hours",
    "tasks_completed"
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

if uploaded_file is not None:
    st.sidebar.success("Dataset uploaded successfully!")


# Data cleaning and validation
df = df[required_columns].copy()

numeric_columns = required_columns[2:]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

df = df.dropna().drop_duplicates()

if df.empty:
    st.error("No valid records found in the dataset.")
    st.stop()

if (df[numeric_columns] < 0).any().any():
    st.error("Numeric values cannot be negative.")
    st.stop()

if (df["focus_hours"] > df["coding_hours"]).any():
    st.error("Focus hours cannot exceed coding hours.")
    st.stop()

# Productivity analysis
df["productivity_score"] = (
    df["commits"] * 2
    + df["tasks_completed"] * 3
    + df["focus_hours"] * 2
    - df["interruptions"]
)

# Flow state analysis
df["flow_score"] = (
    df["focus_hours"]
    / df["coding_hours"].replace(0, float("nan"))
    * 100
).round(2)

def classify_flow(score):
    if pd.isna(score):
        return "Unknown"
    elif score >= 70:
        return "High"
    elif score >= 40:
        return "Moderate"
    else:
        return "Low"

df["flow_level"] = df["flow_score"].apply(
    classify_flow
)

# Cognitive load analysis
df["cognitive_load_score"] = (
    df["interruptions"] * 3
    + df["meetings_hours"] * 4
    + df["coding_hours"] * 2
)

def classify_load(score):
    if score >= 35:
        return "High"
    elif score >= 25:
        return "Moderate"
    else:
        return "Low"

df["cognitive_load_level"] = (
    df["cognitive_load_score"].apply(classify_load)
)

# Developer filters
# Date range filter
st.sidebar.header("Date Range Selection")

min_date = df["date"].min().date()
max_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
    key="date_range_filter"
)

if len(selected_dates) == 2:
    start_date, end_date = selected_dates

    df = df[
        (df["date"].dt.date >= start_date)
        & (df["date"].dt.date <= end_date)
    ].copy()

else:
    st.info("Please select both start and end dates.")
    st.stop()

if df.empty:
    st.warning("No records found for selected dates.")
    st.stop()
st.sidebar.header("Developer Selection")

developers = sorted(df["developer_id"].unique())

selected_developers = st.sidebar.multiselect(
    "Select Developers",
    options=developers,
    default=developers,
    key="developer_filter"
)

df = df[
    df["developer_id"].isin(selected_developers)
].copy()

if df.empty:
    st.warning("Please select at least one developer.")
    st.stop()

st.sidebar.success(
    f"{df['developer_id'].nunique()} Developers Selected"
)

# CSV Download
st.sidebar.divider()
st.sidebar.header("Download Results")

csv_data = df.to_csv(index=False).encode("utf-8")

st.sidebar.download_button(
    label="Download Analysis CSV",
    data=csv_data,
    file_name="cognistream_analysis_results.csv",
    mime="text/csv",
    key="download_results"
)

st.sidebar.info(
    "CogniStream Developer Analytics - Version 3.0"
)

st.divider()

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Developers",
    df["developer_id"].nunique()
)

col2.metric(
    "Total Commits",
    int(df["commits"].sum())
)

col3.metric(
    "Average Focus Hours",
    round(df["focus_hours"].mean(), 2)
)

col4.metric(
    "Tasks Completed",
    int(df["tasks_completed"].sum())
)

st.divider()

# Developer-wise chart data
summary = df.groupby("developer_id").agg(
    coding_hours=("coding_hours", "sum"),
    tasks_completed=("tasks_completed", "sum"),
    productivity_score=("productivity_score", "mean"),
    flow_score=("flow_score", "mean"),
    cognitive_load_score=("cognitive_load_score", "mean")
)

# Navigation tabs
tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Overview",
    "📈 Productivity",
    "🎯 Flow State",
    "🧠 Cognitive Load"
])

# Overview
with tab1:
    st.subheader("Developer Activity Overview")
    st.dataframe(df, use_container_width=True)

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("Coding Hours")
        st.bar_chart(summary["coding_hours"])

    with c2:
        st.subheader("Completed Tasks")
        st.bar_chart(summary["tasks_completed"])

# Productivity
with tab2:
    st.subheader("Developer Productivity Analysis")

    st.metric(
        "Average Productivity Score",
        round(df["productivity_score"].mean(), 2)
    )

    st.bar_chart(summary["productivity_score"])

    st.dataframe(
        df[["developer_id", "productivity_score"]]
    )

# Flow State
with tab3:
    st.subheader("Developer Flow State Analysis")

    st.metric(
        "Average Flow Score",
        f"{df['flow_score'].mean():.2f}%"
    )

    st.bar_chart(summary["flow_score"])

    st.dataframe(
        df[["developer_id", "flow_score", "flow_level"]]
    )

# Cognitive Load
with tab4:
    st.subheader("Developer Cognitive Load Analysis")

    st.metric(
        "Average Cognitive Load",
        round(df["cognitive_load_score"].mean(), 2)
    )

    st.bar_chart(summary["cognitive_load_score"])

    st.dataframe(
        df[[
            "developer_id",
            "cognitive_load_score",
            "cognitive_load_level"
        ]]
    )

# Footer
# Daily Activity Trends
st.divider()

st.header("Daily Developer Activity Trends")

daily_trends = df.groupby("date").agg(
    coding_hours=("coding_hours", "sum"),
    commits=("commits", "sum"),
    focus_hours=("focus_hours", "sum"),
    productivity_score=("productivity_score", "mean"),
    flow_score=("flow_score", "mean"),
    cognitive_load_score=("cognitive_load_score", "mean")
).sort_index()

st.subheader("Daily Coding and Focus Hours")

st.line_chart(
    daily_trends[["coding_hours", "focus_hours"]]
)

st.subheader("Daily Commit Trends")

st.line_chart(daily_trends["commits"])

st.subheader("Daily Productivity Trends")

st.line_chart(daily_trends["productivity_score"])

st.subheader("Daily Flow State Trends")

st.line_chart(daily_trends["flow_score"])

st.subheader("Daily Cognitive Load Trends")

st.line_chart(daily_trends["cognitive_load_score"])

st.subheader("Daily Analytics Summary")

st.dataframe(daily_trends)
st.divider()

st.caption(
    "Prototype analytics metrics. "
    "Not scientifically validated measurements."
)

st.caption(
    "CogniStream Developer Analytics | Version 3.0"
)
