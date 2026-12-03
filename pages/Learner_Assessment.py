import streamlit as st

from src.pipeline.prediction_pipeline import (
    PredictPipeline,
    CustomData
)
from src.recommendation.recommendation_engine import (
    RecommendationEngine
)
from src.database.ai_insight_repository import (
    AIInsightRepository
)
from src.database.prediction_repository import (
    PredictionRepository
)

from src.database.recommendation_repository import (
    RecommendationRepository
)

from src.pdf_generator import PDFGenerator

# ==================================
# Load CSS
# ==================================

def load_css():
    with open("styles/style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ==================================
# Page Header
# ==================================

st.title("🎓 Student Support Assessment")

st.markdown("""
Provide learner information below to generate predictions,
recommendations, and AI-powered educator insights.
""")

# ==================================
# Learner Information
# ==================================

st.markdown("## 👤 Learner Information")

col1, col2 = st.columns(2)

with col1:
    gender = st.selectbox(
        "Gender",
        ["M", "F"]
    )

    age_band = st.selectbox(
        "Age Group",
        ["0-35", "35-55", "55<="]
    )

with col2:
    highest_education = st.selectbox(
        "Highest Education",
        [
            "No Formal quals",
            "Lower Than A Level",
            "A Level or Equivalent",
            "HE Qualification",
            "Post Graduate Qualification"
        ]
    )

    disability = st.selectbox(
        "Learning Support Required",
        ["N", "Y"]
    )
# ==================================
# Course Information
# ==================================

st.markdown("## 📚 Course Information")

col1, col2 = st.columns(2)

with col1:
    code_module = st.text_input(
        "Course Module"
    )

    studied_credits = st.number_input(
        "Study Credits",
        min_value=0
    )

with col2:
    code_presentation = st.text_input(
        "Course Presentation"
    )

    num_of_prev_attempts = st.number_input(
        "Previous Attempts",
        min_value=0
    )
# ==================================
# Academic Performance
# ==================================

st.markdown("## 📈 Academic Performance")

col1, col2 = st.columns(2)

with col1:
    avg_score = st.number_input(
        "Average Assessment Score",
        min_value=0.0,
        max_value=100.0
    )

    assessment_count = st.number_input(
        "Number of Assessments",
        min_value=0
    )

with col2:
    max_score = st.number_input(
        "Highest Assessment Score",
        min_value=0.0,
        max_value=100.0
    )

# ==================================
# Engagement Metrics
# ==================================

st.markdown("## 📊 Engagement Metrics")

col1, col2 = st.columns(2)

with col1:
    total_clicks = st.number_input(
        "Total Learning Interactions",
        min_value=0
    )

    avg_clicks = st.number_input(
        "Average Learning Interactions",
        min_value=0.0
    )

with col2:
    activity_count = st.number_input(
        "Learning Activities Completed",
        min_value=0
    )

    engagement_ratio = st.number_input(
        "Engagement Score",
        min_value=0.0
    )

score_efficiency = st.number_input(
    "Learning Efficiency Score",
    min_value=0.0
)

repeat_learner = st.selectbox(
    "Previously Enrolled Learner",
    [0, 1]
)

region = st.text_input(
    "Region"
)

imd_band = st.selectbox(
    "IMD Band",
    [
        "0-10%",
        "10-20%",
        "20-30%",
        "30-40%",
        "40-50%",
        "50-60%",
        "60-70%",
        "70-80%",
        "80-90%",
        "90-100%"
    ]
)
# ==================================
# Generate Button
# ==================================

if st.button("🚀 Generate AI Insight"):

    try:

        custom_data = CustomData(
            code_module=code_module,
            code_presentation=code_presentation,
            gender=gender,
            region=region,
            highest_education=highest_education,
            imd_band=imd_band,
            age_band=age_band,
            num_of_prev_attempts=num_of_prev_attempts,
            studied_credits=studied_credits,
            disability=disability,
            avg_score=avg_score,
            max_score=max_score,
            assessment_count=assessment_count,
            total_clicks=total_clicks,
            avg_clicks=avg_clicks,
            activity_count=activity_count,
            score_efficiency=score_efficiency,
            engagement_ratio=engagement_ratio,
            repeat_learner=repeat_learner
        )

        # Create DataFrame
        pred_df = custom_data.get_data_as_dataframe()

        # Prediction Pipeline
        predict_pipeline = PredictPipeline()

        prediction, probability = predict_pipeline.predict(
            pred_df
        )

        prediction_value = prediction[0]
        probability_value = probability[0]

        # Learning Status
        if probability_value >= 0.80:
            learning_status = "On Track"

        elif probability_value >= 0.50:
            learning_status = "Making Good Progress"

        elif probability_value >= 0.30:
            learning_status = "Needs Additional Attention"

        else:
            learning_status = "Needs Immediate Support"

        # Prediction Label
        if prediction_value == 1:

            prediction_label = (
                "Student On Track to Succeed"
            )

        else:

            prediction_label = (
                "Additional Learning Support Recommended"
            )

        # Recommendation Engine
        from src.pipeline.segmentation_pipeline import (
            SegmentationPipeline
        )

        # Learner Segmentation

        segment_pipeline = (
            SegmentationPipeline()
        )

        cluster_name = (
            segment_pipeline.predict_segment(
                avg_score=avg_score,
                total_clicks=total_clicks,
                activity_count=activity_count,
                engagement_ratio=engagement_ratio,
                score_efficiency=score_efficiency
        )
    )

    # Recommendation Engine

        cluster_name = (
            segment_pipeline.predict_segment(
                avg_score=avg_score,
                total_clicks=total_clicks,
                activity_count=activity_count,
                engagement_ratio=engagement_ratio,
                score_efficiency=score_efficiency
            )
        )

        # Recommendation Engine

        recommendation_engine = RecommendationEngine()

        recommendation_result = (
            recommendation_engine.generate_recommendation(
                prediction=prediction_value,
                probability=probability_value,
                 cluster_name=cluster_name
        )
    )

        # Save Recommendation

        RecommendationRepository.save_recommendation(
            prediction=prediction_label,
            confidence=float(probability_value),
            priority=recommendation_result["priority"],
            cluster=recommendation_result["cluster"],
            recommendation_text="\n".join(
                recommendation_result["recommendations"]
        )
    )
    
        # Save Results To Session
        st.session_state["prediction"] = (
            prediction_label
        )

        st.session_state["learning_status"] = (
            learning_status
        )

        st.session_state["priority"] = (
            recommendation_result["priority"]
        )

        st.session_state["segment"] = (
            recommendation_result["cluster"]
        )
        
        PredictionRepository.save_prediction(
            prediction=prediction_label,
            learning_status=learning_status,
             priority=recommendation_result["priority"],
            learner_group=recommendation_result["cluster"]
        )

        st.session_state["recommendations"] = (
            recommendation_result["recommendations"]
        )
        st.success(
            "Assessment Completed Successfully"
        )
    except Exception as e:
    
        st.error(
            f"Prediction Error: {str(e)}"
        )

        st.exception(e)
    
# ==================================
# Assessment Results
# ==================================

st.markdown("---")

st.markdown("## 📋 Assessment Results")

# Row 1
col1, col2 = st.columns(2)

with col1:

    st.markdown("### Recommended Action")

    st.info(
        st.session_state.get(
            "prediction",
            "System Ready"
        )
    )

with col2:

    st.markdown("### Learning Status")

    st.success(
        st.session_state.get(
            "learning_status",
            "-"
        )
    )

# Row 2
col3, col4 = st.columns(2)

with col3:

    st.markdown("### Support Priority")

    st.warning(
        st.session_state.get(
            "priority",
            "-"
        )
    )

with col4:

    st.markdown("### Learner Group")

    st.success(
        st.session_state.get(
            "segment",
            "-"
        )
    )

    # ==================================
    # Recommendations
    # ==================================

st.markdown("---")

st.markdown("## ✅ Recommendations")

recommendations = st.session_state.get(
    "recommendations",
    []
)
if recommendations:

    for index, recommendation in enumerate(
        recommendations,
        start=1
    ):

        st.success(
            f"{index}. {recommendation}"
        )
else:

    st.info(
        "Recommendations will appear here after assessment."
    )

# ==================================
# AI Insight Report
# ==================================

st.markdown("---")

st.markdown("## 🤖 AI Insight Report")

ai_report = f"""
SMARTLEARN AI INSIGHT REPORT

Recommended Action:
{st.session_state.get("prediction", "-")}

Learning Status:
{st.session_state.get("learning_status", "-")}

Support Priority:
{st.session_state.get("priority", "-")}

Learner Group:
{st.session_state.get("segment", "-")}

Summary:
The learner has been assessed using academic performance and engagement indicators.

Based on the analysis, the learner is currently classified as
{st.session_state.get("segment", "-")} and requires a support level of
{st.session_state.get("priority", "-")}.

Recommended Actions:
"""

recommendations = st.session_state.get(
    "recommendations",
    []
)

for index, recommendation in enumerate(
    recommendations,
    start=1
):
    ai_report += (
        f"\n{index}. {recommendation}"
    )
    # Save AI Report

if ai_report.strip():

    AIInsightRepository.save_insight(
        ai_report
    )

st.text_area(
    "AI Insight",
    value=ai_report,
    height=350,
    disabled=True
)