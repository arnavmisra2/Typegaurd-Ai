"""
dashboard.py

Main Dashboard Component
TypeGuard AI
"""

import streamlit as st
import pandas as pd

from components.metrics import MetricCards
from components.authentication_card import AuthenticationCard
from components.charts import Charts


class Dashboard:

    @staticmethod
    def show(
        claimed_user,
        predicted_user,
        confidence,
        verified,
        top_predictions,
        model_name
    ):

        # ------------------------------
        # Header
        # ------------------------------

        st.markdown(
            """
            <div style="margin-top:25px;margin-bottom:25px;">

                <h1 style="
                color:white;
                text-align:center;
                font-size:42px;
                ">
                🔒 Authentication Dashboard
                </h1>

            </div>
            """,
            unsafe_allow_html=True
        )

        # ------------------------------
        # Metric Cards
        # ------------------------------

        MetricCards.show(

            confidence=confidence,

            predicted_user=predicted_user,

            status="Verified" if verified else "Rejected"

        )

        # ------------------------------
        # Authentication Card
        # ------------------------------

        AuthenticationCard.show(
            verified,
            confidence
        )

        st.markdown("<br>", unsafe_allow_html=True)

        # ------------------------------
        # Model Information
        # ------------------------------

        left, right = st.columns(2)

        with left:

            st.markdown("## 🧠 Model Information")

            st.info(f"Model : **{model_name.upper()}**")

            st.success("Behavioral Biometric Authentication")

            st.write("Dataset : DSL Strong Password")

            st.write("Classes : 51 Users")

        with right:

            st.markdown("## 📊 Confidence")

            Charts.confidence_gauge(confidence)

            st.metric(

                "Authentication Confidence",

                f"{confidence:.2f}%"

            )

        st.markdown("---")

        # ------------------------------
        # Top Predictions
        # ------------------------------

        st.subheader("🏆 Top 5 Predictions")

        if isinstance(top_predictions, pd.DataFrame):

            st.dataframe(

                top_predictions,

                use_container_width=True,

                hide_index=True

            )

        st.markdown("---")

        # ------------------------------
        # System Status
        # ------------------------------

        col1, col2, col3 = st.columns(3)

        with col1:

            st.success("🟢 System Online")

        with col2:

            st.info("⚡ TensorFlow Loaded")

        with col3:

            st.success("🔐 Authentication Ready")

        st.markdown("<br>", unsafe_allow_html=True)

        # ------------------------------
        # Logout
        # ------------------------------

        center = st.columns([1,2,1])

        with center[1]:

            logout = st.button(

                "🚪 Logout",

                use_container_width=True

            )

        return logout