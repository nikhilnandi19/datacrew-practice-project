import streamlit as st
import pandas as pd
import requests

API_BASE_URL = "http://127.0.0.1:5000"


def get_api_data(endpoint, params=None):
    url = API_BASE_URL + endpoint

    try:
        response = requests.get(url, params=params)

        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API request failed. Status code: {response.status_code}")
            return None

    except requests.exceptions.ConnectionError:
        st.error("Could not connect to Flask API. Make sure api.py is running.")
        return None


st.title("Datacrew API-Based Dashboard")

st.write(
    "This dashboard uses Streamlit as the frontend and Flask as the backend API."
)

st.write(
    "Streamlit is not directly reading the CSV. It is calling Flask API endpoints and displaying the JSON responses."
)


# -----------------------------
# Metrics Section
# -----------------------------

metrics = get_api_data("/api/metrics")

if metrics:
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", metrics["total_students"])
    col2.metric("Avg Exam Score", metrics["average_exam_score"])
    col3.metric("Avg Attendance", metrics["average_attendance"])
    col4.metric("Avg Study Hours", metrics["average_study_hours"])


# -----------------------------
# Placement Counts Section
# -----------------------------

st.subheader("Placement Status Counts")

placement_counts = get_api_data("/api/placement-counts")

if placement_counts:
    placement_counts_df = pd.DataFrame(
        list(placement_counts.items()),
        columns=["placement_status", "count"]
    )

    st.dataframe(placement_counts_df)

    st.bar_chart(
        placement_counts_df.set_index("placement_status")
    )


# -----------------------------
# Dynamic Filters Section
# -----------------------------

st.sidebar.header("Dynamic Filters")

placement_options = get_api_data("/api/placement-options")

if placement_options:
    selected_status = st.sidebar.selectbox(
        "Select placement status",
        placement_options
    )

    min_score = st.sidebar.slider(
        "Minimum exam score",
        min_value=0,
        max_value=100,
        value=80
    )

    filter_params = {
        "placement_status": selected_status,
        "min_score": min_score
    }

    filtered_students = get_api_data(
        "/api/filter-students",
        params=filter_params
    )

    st.subheader("Filtered Students")

    st.write(
        f"Showing students where placement status is **{selected_status}** and exam score is at least **{min_score}**."
    )

    if filtered_students:
        filtered_df = pd.DataFrame(filtered_students)
        st.dataframe(filtered_df)
    else:
        st.write("No students found for this filter.")


# -----------------------------
# Grouped Averages Section
# -----------------------------

st.subheader("Average Values by Placement Status")

averages = get_api_data("/api/averages-by-placement")

if averages:
    averages_df = pd.DataFrame(averages)

    st.dataframe(averages_df)

    st.bar_chart(
        averages_df.set_index("placement_status")
    )


# -----------------------------
# Top Scorers Section
# -----------------------------

st.subheader("Top Scorers")

top_limit = st.slider(
    "Number of top scorers to show",
    min_value=5,
    max_value=20,
    value=10
)

top_scorers = get_api_data(
    "/api/top-scorers",
    params={"limit": top_limit}
)

if top_scorers:
    top_scorers_df = pd.DataFrame(top_scorers)
    st.dataframe(top_scorers_df)


# -----------------------------
# Final Explanation Section
# -----------------------------

st.subheader("Architecture Used")

st.write(
    """
    This dashboard follows a simple 3-tier structure:

    1. Data layer: CSV file and Pandas  
    2. Backend layer: Flask API  
    3. Frontend layer: Streamlit dashboard  

    Streamlit sends requests to Flask. Flask processes the data using Pandas and returns JSON. Streamlit then displays the response.
    """
)