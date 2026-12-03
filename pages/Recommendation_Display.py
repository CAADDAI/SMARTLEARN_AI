import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "artifacts/smartlearn.db"


# ==================================
# Load Recommendations
# ==================================

def load_recommendations():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT *
    FROM recommendations
    ORDER BY recommendation_id DESC
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df

# ==================================
# Load AI Insights
# ==================================

def load_ai_insights():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT *
    FROM ai_insights
    ORDER BY insight_id DESC
    """

    df = pd.read_sql_query(query, conn)

    conn.close()

    return df

    # ==================================
    # Main Page
    # ==================================

def main():

    st.set_page_config(
        page_title="Recommendation History",
        page_icon="🎯",
        layout="wide"
    )

    st.title("🎯 SmartLearn AI Recommendation History")

    recommendation_df = load_recommendations()

    if recommendation_df.empty:

        st.warning(
            "No recommendations found."
        )

        return

    # ==================================
    # SEARCH & FILTER
    # ==================================

    st.markdown(
        "## 🔍 Search & Filter"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        selected_id = st.selectbox(
            "Recommendation ID",
            ["All"] +
            recommendation_df[
                "recommendation_id"
            ]
            .astype(str)
            .tolist()
        )

    with col2:

        selected_priority = st.selectbox(
            "Priority",
            ["All"] +
            sorted(
                recommendation_df[
                    "priority"
                ].dropna().unique()
            )
        )

    with col3:

        selected_group = st.selectbox(
            "Learner Group",
            ["All"] +
            sorted(
                recommendation_df[
                    "cluster"
                ].dropna().unique()
            )
        )

    filtered_df = recommendation_df.copy()

    if selected_id != "All":

        filtered_df = (
            filtered_df[
                filtered_df[
                    "recommendation_id"
                ].astype(str)
                == selected_id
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

    if selected_group != "All":

        filtered_df = (
            filtered_df[
                filtered_df[
                    "cluster"
                ] == selected_group
            ]
        )

    st.metric(
        "Recommendation Records",
        len(filtered_df)
    )

    st.divider()

    # ==================================
    # LATEST RECOMMENDATIONS
    # ==================================

    st.subheader(
        "📊 Latest Recommendations"
    )

    latest_five = (
        filtered_df
        .sort_values(
            by="recommendation_id",
            ascending=False
        )
        .head(5)
    )

    history_df = latest_five[
        [
            "recommendation_id",
            "prediction",
            "priority",
            "cluster",
            "created_date"
        ]
    ]

    history_df.columns = [
        "ID",
        "Recommended Action",
        "Support Priority",
        "Learner Group",
        "Created Date"
    ]

    st.dataframe(
        history_df,
        use_container_width=True,
        hide_index=True
    )

    # ==================================
    # OLDER RECOMMENDATIONS
    # ==================================

    with st.expander(
        "📂 View Older Recommendations"
    ):

        older_recommendations = (
            filtered_df
            .sort_values(
                by="recommendation_id",
                ascending=False
            )
            .iloc[5:]
        )

        if older_recommendations.empty:

            st.info(
                "No older recommendations available."
            )

        else:

            st.dataframe(
                older_recommendations,
                use_container_width=True,
                hide_index=True
            )

    st.divider()
# ==================================
# Run Page
# ==================================

if __name__ == "__main__":
    main()