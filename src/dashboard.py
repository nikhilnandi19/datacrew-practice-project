import streamlit as st
import pandas as pd

# adding titles and subtitles
st.title("Datacrew Practice Dashboard")

st.write(
    "This dashboard explores a student performance dataset using basic Pandas and Streamlit."
)

# loading the dataset
# ------------------------------------------------------------------------------

df = pd.read_csv("../data/practice_data1.csv")

st.sidebar.header("Filters")

placement_options = df["placement_status"].unique()

selected_status = st.sidebar.selectbox(
    "Select placement status",
    placement_options
)

filtered_df = df[df["placement_status"] == selected_status]

average_exam_score = df["exam_score"].mean()
average_attendance = df["attendance"].mean()
total_students = df.shape[0]

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", total_students)
col2.metric("Avg Exam Score", round(average_exam_score, 2))
col3.metric("Avg Attendance", round(average_attendance, 2))
# ------------------------------------------------------------------------------

#displaying a dataset preview
# ------------------------------------------------------------------------------
st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Filtered Data")
st.write(f"Showing rows where placement status is: {selected_status}")
st.dataframe(filtered_df)

st.subheader("Dataset Shape")
st.write(f"Rows: {df.shape[0]}")
st.write(f"Columns: {df.shape[1]}")

st.subheader("Column Names")
st.write(list(df.columns))

st.subheader("Summary Statistics")
st.write(df.describe())

st.subheader("Missing Values")
st.write(df.isnull().sum())

st.subheader("Placement Status Counts")
placement_counts = df["placement_status"].value_counts()
st.bar_chart(placement_counts)

st.subheader("Average Scores by Placement Status")
avg_by_placement = df.groupby("placement_status")[[
    "study_hours",
    "attendance",
    "exam_score"
]].mean()

st.dataframe(avg_by_placement)
st.bar_chart(avg_by_placement)

st.subheader("Top 10 Exam Scores")
top_scores = df.sort_values("exam_score", ascending=False).head(10)
st.dataframe(top_scores)