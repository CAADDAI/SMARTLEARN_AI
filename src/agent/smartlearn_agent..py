import sys

from src.exception import CustomException
from src.logger import logger

from src.database.ai_insight_repository import (
    AIInsightRepository
)

class SmartLearnAgent:

    def __init__(self):
        pass

    def generate_insight(
        self,
        prediction,
        confidence,
        priority,
        cluster,
        recommendations
    ):

        try:

            report = f"""
SMARTLEARN AI INSIGHT REPORT

Learner Segment:
{cluster}

Prediction:
{prediction}

Confidence Level:
{confidence}

Priority Level:
{priority}

Summary

The learner belongs to the
'{cluster}' segment.

Based on the predictive analysis,
the learner has been classified as:

'{prediction}'.

Recommended Actions

"""

            for index, recommendation in enumerate(
                recommendations,
                start=1
            ):

                report += (
                    f"{index}. {recommendation}\n"
                )

            logger.info(
                "Insight Generated Successfully"
            )

            return report

        except Exception as e:

            logger.error(str(e))

            raise CustomException(
                e,
                sys
            )


if __name__ == "__main__":