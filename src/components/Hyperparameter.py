import os
import sys

from dataclasses import dataclass

from sklearn.model_selection import RandomizedSearchCV

from catboost import CatBoostClassifier

from src.exception import CustomException
from src.logger import logger
from src.utils import save_object


@dataclass
class HyperparameterConfig:

    tuned_model_file_path = os.path.join(
        "artifacts",
        "tuned_model.pkl"
    )


class ModelTuner:

    def __init__(self):
        self.hyperparameter_config = HyperparameterConfig()

    def initiate_model_tuning(
        self,
        train_array,
        test_array
    ):

        try:

            logger.info(
                "Starting Hyperparameter Tuning"
            )

            X_train = train_array[:, :-1]
            y_train = train_array[:, -1]

            X_test = test_array[:, :-1]
            y_test = test_array[:, -1]

            model = CatBoostClassifier(
                random_state=42,
                verbose=False
            )

            param_grid = {

                "depth": [4, 6, 8, 10],

                "learning_rate": [
                    0.01,
                    0.05,
                    0.1
                ],

                "iterations": [
                    100,
                    300,
                    500
                ],

                "l2_leaf_reg": [
                    1,
                    3,
                    5,
                    7
                ]
            }

            logger.info(
                "Randomized Search Started"
            )

            random_search = RandomizedSearchCV(
                estimator=model,
                param_distributions=param_grid,
                n_iter=20,
                cv=5,
                scoring="accuracy",
                n_jobs=-1,
                random_state=42,
                verbose=1
            )

            random_search.fit(
                X_train,
                y_train
            )

            best_model = (
                random_search.best_estimator_
            )

            best_params = (
                random_search.best_params_
            )

            best_score = (
                random_search.best_score_
            )

            logger.info(
                f"Best Parameters: {best_params}"
            )

            logger.info(
                f"Best CV Score: {best_score:.4f}"
            )

            save_object(
                file_path=self.hyperparameter_config.tuned_model_file_path,
                obj=best_model
            )

            logger.info(
                "Tuned model saved successfully"
            )

            print(
                "\n========== HYPERPARAMETER TUNING =========="
            )

            print(
                f"\nBest Parameters:\n{best_params}"
            )

            print(
                f"\nBest Cross Validation Score: {best_score:.4f}"
            )

            return (
                best_model,
                best_params,
                best_score
            )

        except Exception as e:

            logger.error(str(e))

            raise CustomException(e, sys)


if __name__ == "__main__":

    from src.components.data_ingestion import DataIngestion
    from src.components.data_transformation import DataTransformation

    ingestion = DataIngestion()

    train_path, test_path, _ = (
        ingestion.initiate_data_ingestion()
    )

    transformer = DataTransformation()

    train_arr, test_arr, _ = (
        transformer.initiate_data_transformation(
            train_path,
            test_path
        )
    )

    tuner = ModelTuner()

    tuner.initiate_model_tuning(
        train_arr,
        test_arr
    )