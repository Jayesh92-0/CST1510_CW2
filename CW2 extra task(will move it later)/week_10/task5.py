import os
import sqlite3

# Database lives in the same folder as this script (week_10)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "lab_week9.db")

conn = sqlite3.connect(DB_FILE)


def update_role(conn, username, new_role):
    """Change a user's role. Returns True if a row was updated."""
    cursor = conn.execute(
        "UPDATE users SET role = ? WHERE username = ?",
        (new_role, username),
    )
    conn.commit()
    if cursor.rowcount == 0:
        print(f"No user called '{username}' - nothing updated")
        return False
    print(f"Updated '{username}' to role '{new_role}'")
    return True


def delete_user(conn, username):
    """Delete a user. Returns True if a row was deleted."""
    cursor = conn.execute(
        "DELETE FROM users WHERE username = ?",
        (username,),
    )
    conn.commit()
    if cursor.rowcount == 0:
        print(f"No user called '{username}' - nothing deleted")
        return False
    print(f"Deleted '{username}'")
    return True


update_role(conn, "bob", "moderator")
delete_user(conn, "charlie")

print("\nRemaining users:")
for row in conn.execute("SELECT id, username, role FROM users"):
    print(" ", row)

conn.close()