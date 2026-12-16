import os

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Students", page_icon="🎓", layout="wide")

# ---------- Authentication guard (same as the dashboard) ----------
if not st.session_state.get("logged_in", False):
    st.warning("Please log in to view this page.")
    st.switch_page("Home.py")
    st.stop()

# This file is in week_11/pages, so go up one level to week_11
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_FILE = os.path.join(BASE_DIR, "DATA", "students.csv")


# ---------- Task 8: Caching ----------
# Streamlit reruns this WHOLE script every time a widget changes (moving the
# slider, picking a city...). Without caching, the CSV would be read from disk
# on every one of those reruns. @st.cache_data stores the DataFrame the first
# time the function runs; later reruns with the same argument get the stored
# copy instantly instead of reading the file again, so the app feels faster.
@st.cache_data
def load_students(path):
    return pd.read_csv(path)


students = load_students(CSV_FILE)

st.title("🎓 Student Overview")

# ---------- Task 6: Interactive filters (sidebar) ----------
st.sidebar.header("Filters")
cities = ["All"] + sorted(students["City"].unique())
city = st.sidebar.selectbox("City", cities)
min_grade = st.sidebar.slider(
    "Minimum grade",
    min_value=0,
    max_value=100,
    value=0,
)

filtered = students[students["Grade"] >= min_grade]
if city != "All":
    filtered = filtered[filtered["City"] == city]

# ---------- Task 5 + 7: Metrics in columns ----------
col1, col2, col3 = st.columns(3)
col1.metric("Students", len(filtered))
if len(filtered) > 0:
    col2.metric("Average grade", f"{filtered['Grade'].mean():.1f}")
    col3.metric("Average attendance", f"{filtered['Attendance'].mean():.1f}%")
else:
    col2.metric("Average grade", "-")
    col3.metric("Average attendance", "-")
    st.info("No students match these filters.")

# ---------- Task 7: Tabs ----------
tab_table, tab_charts = st.tabs(["Table", "Charts"])

with tab_table:
    # Task 5: show the data
    st.dataframe(filtered, hide_index=True)

with tab_charts:
    st.subheader("Average grade per course")
    if len(filtered) > 0:
        st.bar_chart(filtered.groupby("Course")["Grade"].mean())
