import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

DB_PATH = "artifacts/smartlearn.db"


def load_prediction_history():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT *
    FROM prediction_history
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


def load_recommendations():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT *
    FROM recommendations
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


def load_ai_insights():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT *
    FROM ai_insights
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


st.set_page_config(
    page_title="Dashboard Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 SmartLearn AI Dashboard")

filtered_df = load_prediction_history()

# ==================================
# DASHBOARD FILTERS
# ==================================

st.markdown("## 🔍 Dashboard Filters")

col1, col2 = st.columns(2)

with col1:

    selected_segment = st.selectbox(
        "Learner Group",
        ["All"] +
        sorted(
            filtered_df[
                "learner_group"
            ].dropna().unique()
        )
    )

with col2:

    selected_priority = st.selectbox(
        "Support Priority",
        ["All"] +
        sorted(
            filtered_df[
                "priority"
            ].dropna().unique()
        )
    )

filtered_df = filtered_df.copy()

if selected_segment != "All":

    filtered_df = (
        filtered_df[
            filtered_df[
                "learner_group"
            ] == selected_segment
        ]
    )

if selected_priority != "All":

    filtered_df = (
        filtered_df[
            filtered_df[
                "priority"
            ] == selected_priority
        ]
    )

recommendation_df = load_recommendations()
ai_insight_df = load_ai_insights()

# ==================================
# KPI CARDS
# ==================================


col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "At Risk",
        len(
            filtered_df[
                filtered_df["learner_group"]
                == "At Risk Learners"
            ]
        )
    )

with col2:
    st.metric(
        "Consistent",
        len(
            filtered_df[
                filtered_df["learner_group"]
                == "Consistent Learners"
            ]
        )
    )

with col3:
    st.metric(
        "Highly Engaged",
        len(
            filtered_df[
                filtered_df["learner_group"]
                == "Highly Engaged Learners"
            ]
        )
    )

with col4:
    st.metric(
        "Independent",
        len(
            filtered_df[
                filtered_df["learner_group"]
                == "Independent Learners"
            ]
        )
    )
total_assessments = len(
    filtered_df
)

total_recommendations = len(
    recommendation_df
)

total_ai_insights = len(
    ai_insight_df
)

critical_cases = len(
    filtered_df[
        filtered_df["priority"] == "Critical"
    ]
) if not filtered_df.empty else 0

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Total Assessments",
        total_assessments
    )

with col2:

    st.metric(
        "Recommendations",
        total_recommendations
    )

with col3:

    st.metric(
        "AI Insights",
        total_ai_insights
    )

with col4:

    st.metric(
        "Critical Cases",
        critical_cases
    )

# ==================================
# LEARNER SEGMENTS
# ==================================

st.markdown("---")

st.subheader(
    "📚 Learner Segment Distribution"
)

if not filtered_df.empty:

    segment_counts = (
        filtered_df["learner_group"]
        .value_counts()
        .reset_index()
    )

    segment_counts.columns = [
        "Learner Group",
        "Count"
    ]

fig = px.bar(
    segment_counts,
    x="Learner Group",
    y="Count",
    color="Learner Group",
    title="Learner Segment Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==================================
# SUPPORT PRIORITY
# ==================================

st.markdown("---")

st.subheader(
    "🚨 Support Priority Distribution"
)

if not filtered_df.empty:

    priority_counts = (
        filtered_df["priority"]
        .value_counts()
        .reset_index()
    )

    priority_counts.columns = [
        "Priority",
        "Count"
    ]
fig = px.pie(
    priority_counts,
    names="Priority",
    values="Count",
    hole=0.45
    
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==================================
# RECOMMENDATION SUMMARY
# ==================================

st.markdown("---")

st.subheader(
    "🎯 Recommendation Summary"
)

if not recommendation_df.empty:

    recommendation_counts = (
        recommendation_df["prediction"]
        .value_counts()
        .reset_index()
    )

    recommendation_counts.columns = [
        "Recommendation",
        "Count"
    ]

    fig = px.bar(
        recommendation_counts,
        x="Recommendation",
        y="Count",
        color="Recommendation",
        text_auto=True,
        title="Recommendation Summary"
    )

    fig.update_layout(
        template="plotly_dark"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
st.markdown("---")
st.subheader("📈 Assessment Trend")

trend_df = filtered_df.copy()

trend_df["created_date"] = pd.to_datetime(
    trend_df["created_date"]
)

daily_counts = (
    trend_df.groupby(
        trend_df["created_date"].dt.date
    )
    .size()
    .reset_index(name="Assessments")
)

fig = px.line(
    daily_counts,
    x="created_date",
    y="Assessments",
    markers=True,
    title="Assessment Trends"
)

fig.update_layout(
    template="plotly_dark"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ==================================
# LATEST ACTIVITY
# ==================================

st.markdown("---")

st.subheader(
    "📈 Recent Assessments"
)

if not filtered_df.empty:

    st.dataframe(
        filtered_df.sort_values(
            by="prediction_id",
            ascending=False
        ).head(10),
        use_container_width=True
    )

    success_count = len(
    filtered_df[
        filtered_df["prediction"] ==
        "Student On Track to Succeed"
    ]
)

success_rate = round(
    (success_count / total_assessments) * 100,
    1
)
st.metric(
    "Success Rate",
    f"{success_rate}%"
)