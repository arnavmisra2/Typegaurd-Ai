"""
=========================================================
TypeGuard AI
Behavioral Biometric Authentication System
=========================================================
"""

import base64
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

# ==========================
# Pages
# ==========================

from pages.login import LoginPage
from pages.dashboard import DashboardPage
from pages.Model_Analytics import AnalyticsPage
from pages.Prediction_history import PredictionHistory
from pages.about import AboutPage

# ==========================
# Backend
# ==========================

from src.authentication import AuthenticationEngine

# ==========================
# Components
# ==========================

from components.navbar import Navbar
from components.footer import Footer

# =====================================================
# Streamlit Config
# =====================================================

st.set_page_config(
    page_title="TypeGuard AI",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =====================================================
# Hide Streamlit UI
# =====================================================

st.markdown(
    """
<style>

#MainMenu{
visibility:hidden;
}

header{
visibility:hidden;
}

footer{
visibility:hidden;
}

[data-testid="stSidebar"]{
display:none;
}

</style>
""",
    unsafe_allow_html=True,
)

# =====================================================
# CSS
# =====================================================

def load_css():

    css = Path("assets/style.css")

    if css.exists():

        with open(css, "r", encoding="utf-8") as f:

            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )

load_css()

# =====================================================
# Background
# =====================================================

def set_background():

    image = Path("assets/bg.png")

    if not image.exists():
        return

    with open(image, "rb") as img:

        encoded = base64.b64encode(img.read()).decode()

    st.markdown(
        f"""
<style>

.stApp{{
background-image:url("data:image/png;base64,{encoded}");
background-size:cover;
background-position:center;
background-repeat:no-repeat;
background-attachment:fixed;
}}

</style>
""",
        unsafe_allow_html=True,
    )

set_background()

# =====================================================
# Cache Authentication Model
# =====================================================

@st.cache_resource
def load_authentication(model_name):

    return AuthenticationEngine(
        model_name=model_name
    )

# =====================================================
# Session State
# =====================================================

defaults = {

    "authenticated": False,

    "username": "",

    "page": "Home",

    "model": "lstm",

    "result": None,

    "top_predictions": None,

    "history": pd.DataFrame(

        columns=[
            "Claimed User",
            "Predicted User",
            "Confidence",
            "Status",
        ]

    ),

}

for key, value in defaults.items():

    if key not in st.session_state:

        st.session_state[key] = value

# =====================================================
# Navbar
# =====================================================

Navbar.load()

page = st.session_state.page

# =====================================================
# HOME
# =====================================================

if page == "Home":

    username, password, phrase, model, login = LoginPage.show()

    if login:

        username = username.strip()

        if username == "":

            st.error("Please enter username.")

            st.stop()

        st.session_state.model = model.lower()

        with st.spinner("Authenticating..."):

            try:

                auth = load_authentication(
                    st.session_state.model
                )

                # --------------------------------------------------
                # TEMPORARY SAMPLE
                # Replace with FeatureExtractor later
                # --------------------------------------------------

                sample = np.array([
                    0.1491,0.3979,0.2488,0.1069,0.1674,
                    0.0605,0.1169,0.2212,0.1043,0.1417,
                    1.1885,1.0468,0.1146,1.6055,1.4909,
                    0.1067,0.7590,0.6523,0.1016,0.2136,
                    0.1120,0.1349,0.1484,0.0135,0.0932,
                    0.3515,0.2583,0.1338,0.3509,0.2171,
                    0.0742
                ])

                result = auth.authenticate(sample, username)

                prediction = auth.predictor.predict(sample)

                top_predictions = auth.predictor.top_predictions(sample)

                # ---------- Debug ----------
                with st.expander("Debug Information", expanded=True):

                    st.subheader("Prediction")

                    st.json(prediction)

                    st.subheader("Authentication")

                    st.json(result)

                    st.subheader("Top Predictions")

                    st.dataframe(top_predictions)

                # ---------- Save Session ----------
                st.session_state.result = result
                st.session_state.top_predictions = top_predictions
                st.session_state.username = username
                st.session_state.authenticated = result["Verified"]

                st.session_state.history.loc[
                    len(st.session_state.history)
                ] = [

                    result["Claimed User"],
                    result["Predicted User"],
                    result["Confidence (%)"],
                    result["Status"]

                ]

# ---------- Authentication Result ----------
                if result["Verified"]:

                    st.success("✅ Authentication Successful")

                    st.session_state.page = "Dashboard"

                    st.rerun()

                else:

                    st.error("❌ Authentication Failed")

                    st.info(
                        f"""
                        Claimed User : {result['Claimed User']}

                        Predicted User : {result['Predicted User']}

                        Confidence : {result['Confidence (%)']}%
                        """
                    )

            except Exception as e:

                st.exception(e)
                    
# =====================================================
# DASHBOARD
# =====================================================

elif page == "Dashboard":

    if not st.session_state.authenticated:

        st.warning("Please authenticate first.")

        st.session_state.page = "Home"

        st.rerun()

    result = st.session_state.result

    logout = DashboardPage.show(

        claimed_user=result["Claimed User"],

        predicted_user=result["Predicted User"],

        confidence=result["Confidence (%)"],

        verified=result["Verified"],

        top_predictions=st.session_state.top_predictions,

        model_name=st.session_state.model.upper()

    )

    if logout:

        st.session_state.clear()

        st.rerun()


# =====================================================
# ANALYTICS
# =====================================================

elif page == "Analytics":

    if not st.session_state.authenticated:

        st.warning("Please authenticate first.")

        st.session_state.page = "Home"

        st.rerun()

    AnalyticsPage.show(

        lstm_accuracy=97.82,

        gru_accuracy=96.71,

        model_name=st.session_state.model

    )


# =====================================================
# HISTORY
# =====================================================

elif page == "History":

    if not st.session_state.authenticated:

        st.warning("Please authenticate first.")

        st.session_state.page = "Home"

        st.rerun()

    PredictionHistory.show(
        st.session_state.history
    )


# =====================================================
# ABOUT
# =====================================================

elif page == "About":

    AboutPage.show()
# =====================================================
# FOOTER
# =====================================================

Footer.show()

# =====================================================
# LOGOUT
# =====================================================

if st.session_state.authenticated:

    st.markdown("<br>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns([4, 1, 4])

    with col2:

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):

            # Preserve history if desired
            history = st.session_state.history.copy()

            # Clear everything
            st.session_state.clear()

            # Restore default session state
            st.session_state.authenticated = False
            st.session_state.username = ""
            st.session_state.page = "Home"
            st.session_state.model = "lstm"
            st.session_state.result = None
            st.session_state.top_predictions = None
            st.session_state.history = history

            st.success("Logged out successfully.")

            st.rerun()