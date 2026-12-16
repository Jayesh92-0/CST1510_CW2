import streamlit as st

st.set_page_config(page_title="Login", page_icon="🔐")

# Hardcoded test users - for the lab only, never store real passwords like this
TEST_USERS = {
    "alice": {"password": "alice123", "role": "admin"},
    "bob": {"password": "bob123", "role": "user"},
}

# Initialise session state (only the first time the script runs)
for key, default in {"logged_in": False, "username": None, "role": None}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# Already logged in? Go straight to the dashboard
if st.session_state.logged_in:
    st.switch_page("pages/1_Dashboard.py")

st.title("🔐 Login")

with st.form("login_form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submitted = st.form_submit_button("Log in")

if submitted:
    user = TEST_USERS.get(username)
    if user and user["password"] == password:
        st.session_state.logged_in = True
        st.session_state.username = username
        st.session_state.role = user["role"]
        st.success(f"Welcome, {username}!")
        st.switch_page("pages/1_Dashboard.py")
    else:
        st.error("Invalid credentials")
