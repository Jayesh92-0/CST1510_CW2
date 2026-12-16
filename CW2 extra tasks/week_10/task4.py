import os
import sqlite3

# Database lives in the same folder as this script (week_10)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "lab_week9.db")

conn = sqlite3.connect(DB_FILE)


def get_all_users(conn):
    """Return every user as a list of tuples."""
    cursor = conn.execute("SELECT id, username, password_hash, role FROM users")
    return cursor.fetchall()


def get_user(conn, username):
    """Return one user as a tuple, or None if not found."""
    cursor = conn.execute(
        "SELECT id, username, password_hash, role FROM users WHERE username = ?",
        (username,),
    )
    return cursor.fetchone()


users = get_all_users(conn)
if not users:
    print("No users found - run task3.py first.")
else:
    print("All users:")
    for user_id, username, password_hash, role in users:
        print(f"  {user_id}  {username:<8} {role:<6} {password_hash[:20]}...")

print("\nget_user('alice'):", get_user(conn, "alice"))
print("get_user('zara'): ", get_user(conn, "zara"))

conn.close()