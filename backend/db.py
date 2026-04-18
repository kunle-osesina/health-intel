import sqlite3
import json
from datetime import datetime
import os

# -------------------------------------------------
# DATABASE PATH (single source of truth)
# -------------------------------------------------
DB_PATH = os.path.join("storage", "health_intel.db")


# -------------------------------------------------
# INIT DB
# -------------------------------------------------
def init_db():
    os.makedirs("storage", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS intelligence (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data TEXT,
        created_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# -------------------------------------------------
# SAVE RESULT
# -------------------------------------------------
def save_result(result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO intelligence (data, created_at) VALUES (?, ?)",
        (json.dumps(result), datetime.utcnow().isoformat())
    )

    conn.commit()
    conn.close()


# -------------------------------------------------
# GET ALL RESULTS
# -------------------------------------------------
def get_all_results():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT data, created_at FROM intelligence ORDER BY id DESC")
    rows = cursor.fetchall()

    conn.close()

    results = []
    for row in rows:
        item = json.loads(row[0])
        item["created_at"] = row[1]
        results.append(item)

    return results