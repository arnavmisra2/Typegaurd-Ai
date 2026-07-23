"""
Prediction History
"""

import streamlit as st


class PredictionHistory:

    @staticmethod
    def show(history):

        st.title("📜 Authentication History")

        if history is None or history.empty:

            st.info("No authentication history available.")

        else:

            st.dataframe(

                history,

                use_container_width=True,

                hide_index=True

            )