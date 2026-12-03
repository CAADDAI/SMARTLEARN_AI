import sqlite3

conn = sqlite3.connect(
    "artifacts/smartlearn.db"
)

cursor = conn.cursor()

cursor.execute(
    "SELECT * FROM ai_insights"
)

rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()