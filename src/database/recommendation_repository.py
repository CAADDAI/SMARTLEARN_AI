from src.database.db_connection import get_connection


class RecommendationRepository:

    @staticmethod
    def save_recommendation(
        prediction,
        confidence,
        priority,
        cluster,
        recommendation_text
    ):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO recommendations
            (
                prediction,
                confidence,
                priority,
                cluster,
                recommendation_text
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                prediction,
                confidence,
                priority,
                cluster,
                recommendation_text
            )
        )

        conn.commit()

        conn.close()

        print("Recommendation Saved Successfully")