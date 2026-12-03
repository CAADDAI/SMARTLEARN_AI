import os
import sys
import pandas as pd
import pickle

from src.exception import CustomException
from src.logger import logger


class PredictPipeline:

    def __init__(self):
        pass

    def predict(self, features):

        try:

            model_path = os.path.join(
                "artifacts",
                "tuned_model.pkl"
            )

            preprocessor_path = os.path.join(
                "artifacts",
                "preprocessor.pkl"
            )

            logger.info(
                "Loading Preprocessor and Model"
            )

            with open(
                preprocessor_path,
                "rb"
            ) as file_obj:

                preprocessor = pickle.load(
                    file_obj
                )

            with open(
                model_path,
                "rb"
            ) as file_obj:

                model = pickle.load(
                    file_obj
                )

            logger.info(
                "Transformation Started"
            )

            data_scaled = (
                preprocessor.transform(
                    features
                )
            )

            logger.info(
                "Prediction Started"
            )

            prediction = model.predict(
                data_scaled
            )

            probability = (
                model.predict_proba(
                    data_scaled
                )[:, 1]
            )

            return (
                prediction,
                probability
            )

        except Exception as e:

            raise CustomException(
                e,
                sys
            )


class CustomData:

    def __init__(
        self,
        code_module,
        code_presentation,
        gender,
        region,
        highest_education,
        imd_band,
        age_band,
        num_of_prev_attempts,
        studied_credits,
        disability,
        avg_score,
        max_score,
        assessment_count,
        total_clicks,
        avg_clicks,
        activity_count,
        score_efficiency,
        engagement_ratio,
        repeat_learner
    ):

        self.code_module = code_module
        self.code_presentation = code_presentation
        self.gender = gender
        self.region = region
        self.highest_education = highest_education
        self.imd_band = imd_band
        self.age_band = age_band
        self.num_of_prev_attempts = num_of_prev_attempts
        self.studied_credits = studied_credits
        self.disability = disability
        self.avg_score = avg_score
        self.max_score = max_score
        self.assessment_count = assessment_count
        self.total_clicks = total_clicks
        self.avg_clicks = avg_clicks
        self.activity_count = activity_count
        self.score_efficiency = score_efficiency
        self.engagement_ratio = engagement_ratio
        self.repeat_learner = repeat_learner

    def get_data_as_dataframe(self):

        try:

            custom_data_input_dict = {

                "code_module": [self.code_module],
                "code_presentation": [self.code_presentation],
                "gender": [self.gender],
                "region": [self.region],
                "highest_education": [self.highest_education],
                "imd_band": [self.imd_band],
                "age_band": [self.age_band],
                "num_of_prev_attempts": [self.num_of_prev_attempts],
                "studied_credits": [self.studied_credits],
                "disability": [self.disability],
                "avg_score": [self.avg_score],
                "max_score": [self.max_score],
                "assessment_count": [self.assessment_count],
                "total_clicks": [self.total_clicks],
                "avg_clicks": [self.avg_clicks],
                "activity_count": [self.activity_count],
                "score_efficiency": [self.score_efficiency],
                "engagement_ratio": [self.engagement_ratio],
                "repeat_learner": [self.repeat_learner]
            }

            return pd.DataFrame(
                custom_data_input_dict
            )

        except Exception as e:

            raise CustomException(
                e,
                sys
            )
if __name__ == "__main__":

    sample_data = CustomData(
        code_module="AAA",
        code_presentation="2013J",
        gender="M",
        region="Scotland",
        highest_education="A Level or Equivalent",
        imd_band="20-30%",
        age_band="35-55",
        num_of_prev_attempts=0,
        studied_credits=60,
        disability="N",
        avg_score=80,
        max_score=95,
        assessment_count=5,
        total_clicks=1200,
        avg_clicks=240,
        activity_count=20,
        score_efficiency=0.85,
        engagement_ratio=0.90,
        repeat_learner=0
    )

    pred_df = sample_data.get_data_as_dataframe()

    predict_pipeline = PredictPipeline()

    prediction, probability = (
        predict_pipeline.predict(pred_df)
    )
    prediction_label = (
    "On Track to Succeed"
    if prediction[0] == 1
    else "Additional Learning Support Recommended"
)

    print(f"Prediction: {prediction_label}")
    print(f"Confidence: {probability[0]:.2%}")