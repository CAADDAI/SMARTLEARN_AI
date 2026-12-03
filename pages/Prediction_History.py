import streamlit as st
import sqlite3
import pandas as pd

DB_PATH = "artifacts/smartlearn.db"


def load_prediction_history():

    conn = sqlite3.connect(DB_PATH)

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
    page_title="Prediction History",
    page_icon="📈",
    layout="wide"
)

st.title(
    "📈 Prediction History"
)

prediction_df = load_prediction_history()

if prediction_df.empty:

    st.warning(
        "No prediction history available."
    )

else:

    st.markdown(
        "## 🔍 Search & Filter"
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        selected_id = st.selectbox(
            "Assessment ID",
            ["All"] +
            prediction_df[
                "prediction_id"
            ]
            .astype(str)
            .tolist()
        )

    with col2:

        selected_prediction = st.selectbox(
            "Prediction",
            ["All"] +
            sorted(
                prediction_df[
                    "prediction"
                ].dropna().unique()
            )
        )

    with col3:

        selected_priority = st.selectbox(
            "Priority",
            ["All"] +
            sorted(
                prediction_df[
                    "priority"
                ].dropna().unique()
            )
        )

    filtered_df = prediction_df.copy()

    if selected_id != "All":

        filtered_df = (
            filtered_df[
                filtered_df[
                    "prediction_id"
                ].astype(str)
                == selected_id
            ]
        )

    if selected_prediction != "All":

        filtered_df = (
            filtered_df[
                filtered_df[
                    "prediction"
                ] == selected_prediction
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

    st.metric(
        "Prediction Records",
        len(filtered_df)
    )

    st.markdown("---")

    st.subheader(
        "📊 Latest Predictions"
    )

    latest_five = (
        filtered_df
        .sort_values(
            by="prediction_id",
            ascending=False
        )
        .head(5)
    )

    st.dataframe(
        latest_five,
        use_container_width=True,
        hide_index=True
    )

    with st.expander(
        "📂 View Older Predictions"
    ):

        older_predictions = (
            filtered_df
            .sort_values(
                by="prediction_id",
                ascending=False
            )
            .iloc[5:]
        )

        if older_predictions.empty:

            st.info(
                "No older predictions available."
            )

        else:

            st.dataframe(
                older_predictions,
                use_container_width=True,
                hide_index=True
            )