"""
Analytics Page
"""

import streamlit as st

from components.navbar import Navbar
from components.charts import Charts


class AnalyticsPage:

    @staticmethod
    def show(

        lstm_accuracy,

        gru_accuracy,

        model_name="lstm"

    ):



        st.title("📊 Model Analytics")

        Charts.model_comparison(

            lstm_accuracy,

            gru_accuracy

        )

        st.divider()

        Charts.accuracy_curve(model_name)

        st.divider()

        Charts.loss_curve(model_name)