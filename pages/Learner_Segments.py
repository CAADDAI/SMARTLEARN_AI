import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "artifacts/smartlearn.db"


def load_segment_data():

    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT learner_group,
           COUNT(*) AS total_learners
    FROM prediction_history
    GROUP BY learner_group
    ORDER BY total_learners DESC
    """

    df = pd.read_sql_query(
        query,
        conn
    )

    conn.close()

    return df


st.set_page_config(
    page_title="Learner Segments",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Learner Segments")

segment_df = load_segment_data()

if segment_df.empty:

    st.warning(
        "No learner segment data available."
    )

else:

    st.dataframe(
        segment_df,
        use_container_width=True
    )

    st.subheader("Segment Distribution")

for _, row in segment_df.iterrows():

    st.metric(
        label=row["learner_group"],
        value=row["total_learners"]
    )