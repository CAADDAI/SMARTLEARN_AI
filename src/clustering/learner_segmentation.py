import os
import sys
import pandas as pd

from dataclasses import dataclass

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from src.exception import CustomException
from src.logger import logger
from src.utils import save_object

from src.pipeline.segmentation_pipeline import (
    SegmentationPipeline
)

@dataclass
class LearnerSegmentationConfig:

    kmeans_model_path = os.path.join(
        "artifacts",
        "kmeans_model.pkl"
    )

    segmentation_scaler_path = os.path.join(
        "artifacts",
        "segmentation_scaler.pkl"
    )

    segment_output_path = os.path.join(
        "artifacts",
        "learner_segments.csv"
    )

    cluster_summary_path = os.path.join(
        "artifacts",
        "cluster_summary.csv"
    )

    cluster_profile_path = os.path.join(
        "artifacts",
        "cluster_profile.csv"
    )


class LearnerSegmentation:

    def __init__(self):
        self.config = LearnerSegmentationConfig()

    def initiate_segmentation(self):

        try:

            logger.info(
                "Starting Learner Segmentation"
            )

            data_path = os.path.join(
                "artifacts",
                "processed_data.csv"
            )

            df = pd.read_csv(data_path)

            features = [
                "avg_score",
                "total_clicks",
                "activity_count",
                "engagement_ratio",
                "score_efficiency"
            ]

            segmentation_df = df[features]

            scaler = StandardScaler()

            scaled_data = scaler.fit_transform(
                segmentation_df
            )

            save_object(
                file_path=self.config.segmentation_scaler_path,
                obj=scaler
            )

            logger.info(
                "Segmentation Scaler Saved"
            )

            logger.info(
                "Feature Scaling Completed"
            )

            kmeans = KMeans(
                n_clusters=4,
                random_state=42,
                n_init=10
            )

            clusters = kmeans.fit_predict(
                scaled_data
            )

            df["cluster_number"] = clusters

            save_object(
                file_path=self.config.kmeans_model_path,
                obj=kmeans
            )

            logger.info(
                "KMeans Model Saved"
            )

            cluster_names = {
                0: "Consistent Learners",
                1: "Highly Engaged Learners",
                2: "At Risk Learners",
                3: "Independent Learners"
            }

            df["cluster_name"] = (
                df["cluster_number"]
                .map(cluster_names)
            )

            df.to_csv(
                self.config.segment_output_path,
                index=False
            )

            cluster_summary = (
                df.groupby("cluster_name")
                .size()
                .reset_index(
                    name="learner_count"
                )
            )

            cluster_summary.to_csv(
                self.config.cluster_summary_path,
                index=False
            )

            cluster_profile = (
                df.groupby("cluster_number")[
                    [
                        "avg_score",
                        "total_clicks",
                        "activity_count",
                        "engagement_ratio",
                        "score_efficiency"
                    ]
                ]
                .mean()
                .round(2)
            )

            cluster_profile.to_csv(
                self.config.cluster_profile_path,
                index=True
            )

            logger.info(
                "Segmentation Completed Successfully"
            )

            print(
                "\n===== LEARNER SEGMENTATION ====="
            )

            print(cluster_summary)

            print(
                "\n===== CLUSTER PROFILE ====="
            )

            print(cluster_profile)

            return df

        except Exception as e:

            logger.error(
                str(e)
            )

            raise CustomException(
                e,
                sys
            )


if __name__ == "__main__":

    segmenter = LearnerSegmentation()

    segmenter.initiate_segmentation()