import streamlit as st

st.set_page_config(page_title="Widget Demo", page_icon="📊", layout="wide")

st.title("Streamlit Core Widgets")
st.subheader("A quick tour of the basics")
st.write("Fill in the fields below and press the button.")

name = st.text_input("Your name")
age = st.number_input("Your age", min_value=0, max_value=120, value=18, step=1)
course = st.selectbox("Course", ["Computer Science", "Cyber Security", "Data Science"])

if st.button("Submit"):
    st.success(f"Thanks {name or 'there'}! You are {age} and study {course}.")

st.subheader("Key numbers")
col1, col2, col3 = st.columns(3)
col1.metric("Students", 120, "+5")
col2.metric("Average grade", "72%", "+1.5%")
col3.metric("Attendance", "88%", "-2%")

st.sidebar.title("Sidebar")
st.sidebar.write("This text lives in the sidebar. Use it for filters and navigation.")
