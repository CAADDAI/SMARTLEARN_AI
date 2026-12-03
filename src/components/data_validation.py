import os
import sys
import pandas as pd

from dataclasses import dataclass

from src.exception import CustomException
from src.logger import logger


@dataclass
class DataValidationConfig:
    validation_status_file: str = os.path.join(
        "artifacts",
        "validation_status.txt"
    )


class DataValidation:

    def __init__(self):
        self.validation_config = DataValidationConfig()

    def validate_all_columns(self) -> bool:

        try:
            logger.info("Starting Data Validation")

            train_path = os.path.join(
                "artifacts",
                "train.csv"
            )

            test_path = os.path.join(
                "artifacts",
                "test.csv"
            )

            # Check if train file exists
            if not os.path.exists(train_path):
                raise FileNotFoundError(
                    f"Train file not found: {train_path}"
                )

            # Check if test file exists
            if not os.path.exists(test_path):
                raise FileNotFoundError(
                    f"Test file not found: {test_path}"
                )

            logger.info("Train and Test files found")

            train_df = pd.read_csv(train_path)
            test_df = pd.read_csv(test_path)

            logger.info("Train and Test datasets loaded")

            validation_status = True

            # Check if datasets are empty
            if train_df.empty:
                validation_status = False
                logger.warning("Train dataset is empty")

            if test_df.empty:
                validation_status = False
                logger.warning("Test dataset is empty")

            # Check missing values
            if train_df.isnull().sum().sum() > 0:
                validation_status = False
                logger.warning(
                    "Missing values found in train dataset"
                )

            if test_df.isnull().sum().sum() > 0:
                validation_status = False
                logger.warning(
                    "Missing values found in test dataset"
                )

            # Check duplicate records
            if train_df.duplicated().sum() > 0:
                validation_status = False
                logger.warning(
                    "Duplicate records found in train dataset"
                )

            if test_df.duplicated().sum() > 0:
                validation_status = False
                logger.warning(
                    "Duplicate records found in test dataset"
                )

            # Check target column exists
            target_column = "target"  # Change if your target name differs

            if target_column not in train_df.columns:
                validation_status = False
                logger.warning(
                    f"Target column '{target_column}' not found in train dataset"
                )

            if target_column not in test_df.columns:
                validation_status = False
                logger.warning(
                    f"Target column '{target_column}' not found in test dataset"
                )

            # Save validation status
            with open(
                self.validation_config.validation_status_file,
                "w"
            ) as file:

                file.write(
                    f"Validation Status: {validation_status}\n"
                )

            logger.info(
                f"Data Validation Status: {validation_status}"
            )

            #train_df = pd.read_csv(train_path)

            #print(train_df.columns.tolist())

            return validation_status

        except Exception as e:
            logger.error(str(e))
            raise CustomException(e, sys)


if __name__ == "__main__":

    obj = DataValidation()

    validation_status = obj.validate_all_columns()

    print(
        f"Validation Status: {validation_status}"
    )