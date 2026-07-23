"""
authentication_card.py

Authentication Result Card
"""

import streamlit as st


class AuthenticationCard:

    @staticmethod
    def show(verified, confidence):

        if verified:
            color = "#00ff95"
            title = "✅ ACCESS GRANTED"
            message = "Identity Verified"
        else:
            color = "#ff3b3b"
            title = "❌ ACCESS DENIED"
            message = "Identity Not Verified"

        st.markdown(
            f"""
            <div style="
                background:rgba(255,255,255,.05);
                border:2px solid {color};
                border-radius:20px;
                padding:30px;
                text-align:center;
                margin-top:20px;
                margin-bottom:20px;
                backdrop-filter:blur(15px);
            ">

                <h2 style="color:{color};">
                    {title}
                </h2>

                <h4 style="color:white;">
                    {message}
                </h4>

                <h3 style="color:white;">
                    Confidence : {confidence:.2f}%
                </h3>

            </div>
            """,
            unsafe_allow_html=True
        )