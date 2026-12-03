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

def create_tables():

    conn = get_connection()

    cursor = conn.cursor()

    # Predictions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (

        prediction_id INTEGER PRIMARY KEY AUTOINCREMENT,

        prediction_result TEXT,

        probability REAL,

        prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Learner Segments Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS learner_segments (

        segment_id INTEGER PRIMARY KEY AUTOINCREMENT,

        cluster_number INTEGER,

        cluster_name TEXT,

        created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    # Recommendations Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS recommendations (

    recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,

    prediction TEXT,

    confidence TEXT,

    priority TEXT,

    cluster TEXT,

    recommendation_text TEXT,

    created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")
    # AI Insights Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ai_insights (

        insight_id INTEGER PRIMARY KEY AUTOINCREMENT,

        insight_text TEXT,

        created_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":

    create_tables()

    print("All Tables Created Successfully")