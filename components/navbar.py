"""
navbar.py

Modern Cyber Security Navbar
"""

import streamlit as st


class Navbar:

    @staticmethod
    def load():

        # Initialize current page
        if "page" not in st.session_state:
            st.session_state.page = "Home"

        # ===============================
        # CSS
        # ===============================

        st.markdown("""
        <style>

        .navbar{

            background:rgba(0,0,0,.60);

            backdrop-filter:blur(18px);

            border:1px solid rgba(255,255,255,.08);

            border-radius:18px;

            padding:18px 30px;

            margin-bottom:25px;

        }

        .logo{

            color:white;

            font-size:30px;

            font-weight:bold;

            letter-spacing:1px;

        }

        .subtitle{

            color:#bdbdbd;

            font-size:14px;

            margin-top:-8px;

        }

        .status{

            text-align:right;

            color:#00ff95;

            font-weight:bold;

            font-size:15px;

        }

        div.stButton > button{

            width:100%;

            background:rgba(255,255,255,.05);

            color:white;

            border:1px solid rgba(255,255,255,.08);

            border-radius:12px;

            height:45px;

            font-weight:600;

            transition:0.3s;

        }

        div.stButton > button:hover{

            background:#ff2b2b;

            color:white;

            border:none;

            box-shadow:0 0 18px red;

        }

        </style>
        """, unsafe_allow_html=True)

        # ===============================
        # Header
        # ===============================

        left, right = st.columns([5,1])

        with left:

            st.markdown("""
            <div class="logo">
            🔐 TypeGuard AI
            </div>

            <div class="subtitle">
            Behavioral Biometric Authentication
            </div>
            """, unsafe_allow_html=True)

        with right:

            st.markdown("""
            <div class="status">
            🟢 System Online
            </div>
            """, unsafe_allow_html=True)

        st.write("")

        # ===============================
        # Navigation
        # ===============================

        c1, c2, c3, c4, c5 = st.columns(5)

        with c1:
            if st.button("🏠 Home", use_container_width=True):
                st.session_state.page = "Home"

        with c2:
            if st.button("📊 Dashboard", use_container_width=True):
                st.session_state.page = "Dashboard"

        with c3:
            if st.button("📈 Analytics", use_container_width=True):
                st.session_state.page = "Analytics"

        with c4:
            if st.button("📜 History", use_container_width=True):
                st.session_state.page = "History"

        with c5:
            if st.button("ℹ️ About", use_container_width=True):
                st.session_state.page = "About"

        st.markdown("<hr>", unsafe_allow_html=True)