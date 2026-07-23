"""
metric_cards.py

Modern Metric Cards for TypeGuard AI
"""

import streamlit as st


class MetricCards:

    @staticmethod
    def show(confidence, predicted_user, status):

        color = "#00ff95" if status.lower() == "verified" else "#ff3b3b"

        icon = "✅" if status.lower() == "verified" else "❌"

        st.markdown(
            f"""
            <style>

            .metric-container{{
                display:flex;
                justify-content:center;
                gap:30px;
                margin-top:25px;
                margin-bottom:20px;
                flex-wrap:wrap;
            }}

            .metric-box{{
                width:260px;
                height:170px;

                background:rgba(255,255,255,.06);

                backdrop-filter:blur(20px);

                border:1px solid rgba(255,255,255,.08);

                border-radius:20px;

                transition:.35s;

                display:flex;
                flex-direction:column;
                justify-content:center;
                align-items:center;

                box-shadow:0 0 15px rgba(255,0,0,.15);

            }}

            .metric-box:hover{{
                transform:translateY(-8px);
                box-shadow:0 0 30px rgba(255,0,0,.5);
            }}

            .metric-title{{
                color:#c7c7c7;
                font-size:15px;
                margin-bottom:15px;
                letter-spacing:1px;
            }}

            .metric-value{{
                font-size:34px;
                font-weight:bold;
                color:white;
            }}

            .status{{
                font-size:32px;
                color:{color};
                font-weight:bold;
            }}

            </style>

            <div class="metric-container">

                <div class="metric-box">

                    <div class="metric-title">
                        CONFIDENCE
                    </div>

                    <div class="metric-value">
                        {confidence:.2f}%
                    </div>

                </div>

                <div class="metric-box">

                    <div class="metric-title">
                        PREDICTED USER
                    </div>

                    <div class="metric-value">
                        {predicted_user}
                    </div>

                </div>

                <div class="metric-box">

                    <div class="metric-title">
                        STATUS
                    </div>

                    <div class="status">
                        {icon} {status.upper()}
                    </div>

                </div>

            </div>

            """,
            unsafe_allow_html=True,
        )