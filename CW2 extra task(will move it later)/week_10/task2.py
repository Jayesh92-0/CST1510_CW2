import os 
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "lab_week9.db")

conn = sqlite3.connect(DB_FILE)

conn.execute("""
    CREATE TABLE IF NOT EXISTS user(
        id  INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL, 
        role text  default 'user'
    )
""")
conn.commit()
print("Table 'users' created")

print("\nColumns:")
for col in conn.execute("PRAGMA table_info(user)"):
    print(f" {col[1]:<14} {col[2]:<8} not null={bool(col[3])} default = {col[4]}")