import os
import sqlite3
import bcrypt

# Database lives in the same folder as this script (week_10)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "lab_week9.db")

conn = sqlite3.connect(DB_FILE)

# Make sure the table exists (so this script also works on its own)
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id            INTEGER PRIMARY KEY AUTOINCREMENT,
        username      TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role          TEXT DEFAULT 'user'
    )
""")


def generate_hash(psw):
    return bcrypt.hashpw(psw.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def add_user(conn, username, password_hash, role="user"):
    """Insert a user using a parameterised query."""
    try:
        conn.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username, password_hash, role),
        )
        conn.commit()
        print(f"Added user '{username}' ({role})")
    except sqlite3.IntegrityError:
        print(f"Could not add '{username}': username already exists")


add_user(conn, "alice", generate_hash("Wonderland1"), "admin")
add_user(conn, "bob", generate_hash("Builder42"))
add_user(conn, "charlie", generate_hash("Choc0late"))

# Show what is in the table now
print("\nUsers in the table:")
for row in conn.execute("SELECT id, username, role FROM users"):
    print(" ", row)

conn.close()