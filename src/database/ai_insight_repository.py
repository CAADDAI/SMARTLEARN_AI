from src.database.db_connection import get_connection


class AIInsightRepository:

    @staticmethod
    def save_insight(
        insight_text
    ):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO ai_insights
            (
                insight_text
            )
            VALUES (?)
            """,
            (
                insight_text,
            )
        )

        conn.commit()

        conn.close()

        print(
            "AI Insight Saved Successfully"
        )