import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "artifacts/smartlearn.db"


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


st.set_page_config(
    page_title="AI Insight History",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Insight History")

insights_df = load_ai_insights()

if insights_df.empty:

    st.warning(
        "No AI insights available."
    )


else:

    st.markdown("## 🔍 Search Insight History")

    selected_insight = st.selectbox(
        "Select Insight ID",
        ["All"] +
        insights_df[
            "insight_id"
        ]
        .astype(str)
        .tolist()
    )

    filtered_df = insights_df.copy()

    if selected_insight != "All":

        filtered_df = (
            filtered_df[
                filtered_df[
                    "insight_id"
                ].astype(str)
                == selected_insight
            ]
        )

    st.metric(
        "Total Insights",
        len(filtered_df)
    )

    st.markdown("---")

    st.subheader(
        "📚 Latest Insights"
    )

    latest_five = (
        filtered_df
        .sort_values(
            by="insight_id",
            ascending=False
        )
        .head(5)
    )

    for _, row in latest_five.iterrows():

        with st.expander(
            f"Insight #{row['insight_id']}"
        ):

            st.text_area(
                "AI Insight",
                value=row["insight_text"],
                height=250,
                disabled=True,
                key=f"latest_{row['insight_id']}"
            )

    with st.expander(
        "📂 View Older Insights"
    ):

        older_insights = (
            filtered_df
            .sort_values(
                by="insight_id",
                ascending=False
            )
            .iloc[5:]
        )

        if older_insights.empty:

            st.info(
                "No older insights available."
            )

        else:

            for _, row in older_insights.iterrows():

                with st.expander(
                    f"Insight #{row['insight_id']}"
                ):

                    st.text_area(
                        "AI Insight",
                        value=row["insight_text"],
                        height=250,
                        disabled=True,
                        key=f"older_{row['insight_id']}"
                    )
            st.text_area(
                "AI Insight",
                value=row["insight_text"],
                height=350,
                disabled=True,
                key=f"insight_{row['insight_id']}"
        )