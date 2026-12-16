import os
import sqlite3

# Database lives in the same folder as this script (week_10)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "lab_week9.db")

conn = sqlite3.connect(DB_FILE)


def get_user_unsafe(conn, username):
    """UNSAFE: user input is pasted straight into the SQL string."""
    query = f"SELECT id, username, role FROM users WHERE username = '{username}'"
    print("  SQL sent:", query)
    return conn.execute(query).fetchall()


def get_user_safe(conn, username):
    """SAFE: parameterised query - input is treated as data, never as SQL."""
    query = "SELECT id, username, role FROM users WHERE username = ?"
    print("  SQL sent:", query, "| value:", repr(username))
    return conn.execute(query, (username,)).fetchall()


attack = "' OR '1'='1"

print("UNSAFE - normal input 'alice':")
print("  Result:", get_user_unsafe(conn, "alice"))

print("\nUNSAFE - malicious input:", attack)
print("  Result:", get_user_unsafe(conn, attack))

print("\nSAFE - malicious input:", attack)
print("  Result:", get_user_safe(conn, attack))

conn.close()

# Why parameterised queries matter:
# In the unsafe version the input becomes part of the SQL command. The quote in
# ' OR '1'='1 closes the username string early, and OR '1'='1' is always true,
# so the WHERE clause matches EVERY row - the attacker gets all users without
# knowing any username. In a login form this could bypass authentication.
#
# With a ? placeholder the database receives the command and the value
# separately. The whole input is treated as one plain text value, so it simply
# looks for a user literally named "' OR '1'='1" and finds nothing.