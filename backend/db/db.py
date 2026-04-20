import sqlite3
import json
from datetime import datetime

DB_PATH = "storage/health_intel.db"


def init_db():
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


def save_result(result):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO intelligence (data, created_at) VALUES (?, ?)",
        (json.dumps(result), datetime.utcnow().isoformat())
    )

    conn.commit()
    conn.close()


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