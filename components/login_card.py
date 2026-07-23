"""
login_card.py

Modern Login Card
"""

import streamlit as st


class LoginCard:

    @staticmethod
    def show():

        st.markdown(
            """
            <div class="glass">

                <h1 class="title">
                    🔐 TypeGuard AI
                </h1>

                <p class="subtitle">
                    Behavioral Biometric Authentication
                </p>

            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<br>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns([1, 2, 1])

        with col2:

            username = st.text_input(
                "Username",
                placeholder="Enter Username"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter Password"
            )

            phrase = st.text_area(
                "Authentication Phrase",
                placeholder="Type the authentication phrase..."
            )

            model = st.selectbox(
                "Model",
                ["LSTM", "GRU"]
            )

            login = st.button(
                "Authenticate",
                use_container_width=True
            )

        return (
            username,
            password,
            phrase,
            model,
            login
        )