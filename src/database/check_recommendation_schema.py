# check_recommendation_schema.py

import sqlite3

conn = sqlite3.connect("artifacts/smartlearn.db")

cursor = conn.cursor()

cursor.execute(
    "PRAGMA table_info(recommendations)"
)

for row in cursor.fetchall():
    print(row)

conn.close()