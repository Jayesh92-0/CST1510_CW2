# Plain dictionary standing in for st.session_state
session_state = {
    "logged_in": False,
    "username": None,
    "role": None,
}


def simulate_login(name, role):
    session_state["logged_in"] = True
    session_state["username"] = name
    session_state["role"] = role


def simulate_logout():
    session_state["logged_in"] = False
    session_state["username"] = None
    session_state["role"] = None


print("Before login: ", session_state)
simulate_login("alice", "admin")
print("After login:  ", session_state)
simulate_logout()
print("After logout: ", session_state)
