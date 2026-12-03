import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "artifacts/smartlearn.db"


def load_assessments():

    conn = sqlite3.connect(
        DB_PATH
    )

    query = """
    SELECT *
    FROM prediction_history
    ORDER BY prediction_id DESC
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


st.set_page_config(
    page_title="Assessment Archive",
    page_icon="📁",
    layout="wide"
)

st.title(
    "📁 Assessment Archive"
)

assessment_df = (
    load_assessments()
)

if assessment_df.empty:

    st.warning(
        "No assessment records found."
    )

else:

    # ==================================
    # SEARCH + FILTERS
    # ==================================

    st.markdown("## 🔍 Search & Filter")

    col1, col2, col3 = st.columns(3)

    with col1:

        search_id = st.text_input(
            "Search Assessment ID"
        )

    with col2:

        selected_group = st.selectbox(
            "Learner Group",
            ["All"] +
            sorted(
                assessment_df[
                    "learner_group"
                ].dropna().unique()
            )
        )

    with col3:

        selected_priority = st.selectbox(
            "Priority",
            ["All"] +
            sorted(
                assessment_df[
                    "priority"
                ].dropna().unique()
            )
        )

    filtered_df = assessment_df.copy()

    if search_id:

        filtered_df = (
            filtered_df[
                filtered_df[
                    "prediction_id"
                ].astype(str)
                .str.contains(
                    search_id
                )
            ]
        )

    if selected_group != "All":

        filtered_df = (
            filtered_df[
                filtered_df[
                    "learner_group"
                ] == selected_group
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

    st.markdown("---")

    st.subheader(
        "Assessment Records"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader(
        "Assessment Details"
    )

    if not filtered_df.empty:

        selected_id = st.selectbox(
            "Select Assessment",
            filtered_df[
                "prediction_id"
            ]
        )

        report = (
            filtered_df[
                filtered_df[
                    "prediction_id"
                ] == selected_id
            ]
            .iloc[0]
        )

        col1, col2 = st.columns(2)

        with col1:

            st.info(
                f"""
Recommended Action

{report['prediction']}
"""
            )

        with col2:

            st.success(
                f"""
Learning Status

{report['learning_status']}
"""
            )

        col3, col4 = st.columns(2)

        with col3:

            st.warning(
                f"""
Support Priority

{report['priority']}
"""
            )

        with col4:

            st.success(
                f"""
Learner Group

{report['learner_group']}
"""
            )

        st.markdown("---")

        st.write(
            f"Assessment ID: {report['prediction_id']}"
        )

        st.write(
            f"Date Created: {report['created_date']}"
        )