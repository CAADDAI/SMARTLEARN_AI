import os
import sys
import pandas as pd

from dataclasses import dataclass
from sklearn.model_selection import train_test_split

from src.exception import CustomException
from src.logger import logger


@dataclass
class DataIngestionConfig:
    train_data_path: str = os.path.join("artifacts", "train.csv")
    test_data_path: str = os.path.join("artifacts", "test.csv")
    data_snapshot_path: str = os.path.join("artifacts", "processed_data.csv")


class DataIngestion:

    def __init__(self):
        self.ingestion_config = DataIngestionConfig()

    def initiate_data_ingestion(self):

        logger.info("Entered Data Ingestion Method")

        try:
            dataset_path = os.path.join(
                "data",
                "processed",
                "smartlearn_processed.csv"
            )

            logger.info(f"Loading dataset from: {dataset_path}")

            df = pd.read_csv(dataset_path)

            logger.info("Dataset loaded successfully")

            os.makedirs(
                os.path.dirname(
                    self.ingestion_config.train_data_path
                ),
                exist_ok=True
            )

            logger.info("Artifacts directory created")

            df.to_csv(
                self.ingestion_config.data_snapshot_path,
                index=False,
                header=True
            )

            logger.info("Processed dataset snapshot saved")

            train_set, test_set = train_test_split(
                df,
                test_size=0.20,
                random_state=42,
                stratify=df["target"]  # Replace 'target' with your actual target column
            )

            logger.info("Train-Test Split Completed")

            train_set.to_csv(
                self.ingestion_config.train_data_path,
                index=False,
                header=True
            )

            logger.info("Training dataset saved")

            test_set.to_csv(
                self.ingestion_config.test_data_path,
                index=False,
                header=True
            )

            logger.info("Testing dataset saved")

            logger.info("Data Ingestion Completed Successfully")

            return (
                self.ingestion_config.train_data_path,
                self.ingestion_config.test_data_path,
                self.ingestion_config.data_snapshot_path
            )

        except Exception as e:
            logger.error(str(e))
            raise CustomException(e, sys)


if __name__ == "__main__":

    obj = DataIngestion()

    train_data, test_data, snapshot_data = (
        obj.initiate_data_ingestion()
    )