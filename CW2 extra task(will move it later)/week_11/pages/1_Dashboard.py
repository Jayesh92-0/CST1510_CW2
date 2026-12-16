import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dashboard", page_icon="📊", layout="wide")

# ---------- Authentication guard ----------
if not st.session_state.get("logged_in", False):
    st.warning("Please log in to view this page.")
    st.switch_page("Home.py")
    st.stop()

# ---------- Welcome ----------
st.title("📊 Incident Dashboard")
st.write(f"Welcome, **{st.session_state.username}** (role: {st.session_state.role})")

# ---------- Sample data ----------
incidents = pd.DataFrame({
    "severity": ["Critical", "High", "Medium", "Low", "High", "Critical", "Medium", "Low"],
    "category": ["Ransomware", "Phishing", "Malware", "Policy", "Phishing", "Malware", "DDoS", "Phishing"],
    "status":   ["Open", "Open", "Closed", "Closed", "In Progress", "Open", "Closed", "Open"],
})

# ---------- Metrics ----------
total = len(incidents)
open_count = (incidents["status"] == "Open").sum()
critical_count = (incidents["severity"] == "Critical").sum()

col1, col2, col3 = st.columns(3)
col1.metric("Total incidents", total)
col2.metric("Open incidents", int(open_count))
col3.metric("Critical incidents", int(critical_count))

# ---------- Chart and table ----------
st.subheader("Incidents per category")
st.bar_chart(incidents["category"].value_counts())

st.subheader("All incidents")
st.dataframe(incidents)

# ---------- Logout ----------
with st.sidebar:
    st.write(f"Logged in as **{st.session_state.username}**")
    if st.button("Logout"):
        st.session_state.clear()
        st.switch_page("Home.py")
