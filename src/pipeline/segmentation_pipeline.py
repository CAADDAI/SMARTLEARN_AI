import joblib
import pandas as pd


class SegmentationPipeline:

    def __init__(self):

        self.kmeans_model = joblib.load(
            "artifacts/kmeans_model.pkl"
        )

        self.scaler = joblib.load(
            "artifacts/segmentation_scaler.pkl"
        )

    def predict_segment(
        self,
        avg_score,
        total_clicks,
        activity_count,
        engagement_ratio,
        score_efficiency
    ):

        features = pd.DataFrame(
            [[
                avg_score,
                total_clicks,
                activity_count,
                engagement_ratio,
                score_efficiency
            ]],
            columns=[
                "avg_score",
                "total_clicks",
                "activity_count",
                "engagement_ratio",
                "score_efficiency"
            ]
        )

        scaled_features = (
            self.scaler.transform(
                features
            )
        )

        cluster_number = (
            self.kmeans_model.predict(
                scaled_features
            )[0]
        )

        cluster_mapping = {

            0: "Consistent Learners",

            1: "Highly Engaged Learners",

            2: "At Risk Learners",

            3: "Independent Learners"
        }

        return cluster_mapping[
            cluster_number
        ]