from src.database.db_connection import get_connection


class PredictionRepository:

    @staticmethod
    def save_prediction(
        prediction,
        learning_status,
        priority,
        learner_group
    ):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO prediction_history
            (
                prediction,
                learning_status,
                priority,
                learner_group
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                prediction,
                learning_status,
                priority,
                learner_group
            )
        )

        conn.commit()

        conn.close()

        print(
            "Prediction Saved Successfully"
        )