import sys

from src.exception import CustomException
from src.logger import logger

from src.database.recommendation_repository import (
    RecommendationRepository
)


class RecommendationEngine:

    def __init__(self):
        pass

    def get_priority_level(
        self,
        prediction,
        probability
    ):

        if prediction == 0:

            if probability < 0.30:
                return "Critical"

            elif probability < 0.50:
                return "High"

            else:
                return "Moderate"

        else:

            if probability > 0.90:
                return "Excellent Progress"

            else:
                return "Good Progress"

    def generate_recommendation(
        self,
        prediction,
        probability,
        cluster_name
    ):

        try:

            recommendations = []

            priority = self.get_priority_level(
                prediction,
                probability
            )

            if prediction == 0:

                prediction_label = (
                    "Additional Learning Support Recommended"
                )

                recommendations.extend([
                    "Provide additional guided learning support",
                    "Break lessons into smaller learning activities",
                    "Increase feedback frequency",
                    "Conduct weekly progress reviews"
                ])

            else:

                prediction_label = (
                    "Student On Track to Succeed"
                )

                recommendations.extend([
                    "Maintain current learning pathway",
                    "Gradually increase learning difficulty",
                    "Monitor ongoing performance"
                ])

            if cluster_name == "Highly Engaged Learners":

                recommendations.extend([
                    "Provide project-based learning activities",
                    "Introduce advanced learning challenges",
                    "Encourage independent exploration"
                ])

            elif cluster_name == "Consistent Learners":

                recommendations.extend([
                    "Maintain structured learning progression",
                    "Gradually introduce advanced concepts"
                ])

            elif cluster_name == "Independent Learners":

                recommendations.extend([
                    "Provide self-paced study activities",
                    "Offer optional enrichment materials",
                    "Encourage autonomous learning"
                ])

            elif cluster_name == "At Risk Learners":

                recommendations.extend([
                    "Increase teacher interaction",
                    "Provide remedial learning exercises",
                    "Monitor engagement closely"
                ])

            logger.info(
                "Recommendation Generated Successfully"
            )

            return {

                "prediction": prediction_label,

                "priority": priority,

                "cluster": cluster_name,

                "recommendations": recommendations
            }

        except Exception as e:

            logger.error(str(e))

            raise CustomException(
                e,
                sys
            )