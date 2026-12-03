import sqlite3
import os

DATABASE_PATH = os.path.join(
    "artifacts",
    "smartlearn.db"
)

def get_connection():
    return sqlite3.connect(
        DATABASE_PATH
    )

conn = get_connection()

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS prediction_history (
    prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,
    prediction TEXT,
    learning_status TEXT,
    priority TEXT,
    learner_group TEXT,
    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()

conn.close()