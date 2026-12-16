import os
import sqlite3
import pandas as pd

pd.set_option("display.max_columns", None)   # show every column
pd.set_option("display.width", 200)

# All files live in the same folder as this script (week_10)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_FILE = os.path.join(BASE_DIR, "lab_week9.db")
CSV_FILE = os.path.join(BASE_DIR, "sample_incidents.csv")

# 1. Create a small CSV file
incidents = pd.DataFrame({
    "incident_id": [1, 2, 3],
    "severity": ["High", "Critical", "Low"],
    "category": ["Phishing", "Ransomware", "Policy"],
    "status": ["Open", "In Progress", "Closed"],
    "description": [
        "Suspicious email asking staff to reset their passwords",
        "Files on the finance server encrypted with a ransom note",
        "Employee installed unapproved software on a work laptop",
    ],
})
incidents.to_csv(CSV_FILE, index=False)
print(f"Created {os.path.basename(CSV_FILE)}")

# 2. Load it into a DataFrame
data = pd.read_csv(CSV_FILE)
print("\nLoaded from CSV:")
print(data)

# 3. Load the DataFrame into SQLite
conn = sqlite3.connect(DB_FILE)
data.to_sql("cyber_incidents", conn, if_exists="replace", index=False)
print("\nSaved to table 'cyber_incidents'")

# 4. Query it back into a DataFrame
result = pd.read_sql("SELECT * FROM cyber_incidents WHERE severity != 'Low'", conn)
print("\nHigh / Critical incidents read back from SQLite:")
print(result)

conn.close()
