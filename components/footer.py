"""
footer.py
"""

import streamlit as st


class Footer:

    @staticmethod
    def show():

        st.markdown(
            """
<style>

.footer{

margin-top:70px;

padding:20px;

text-align:center;

color:#9d9d9d;

font-size:15px;

border-top:1px solid rgba(255,255,255,.08);

}

.footer strong{

color:white;

}

</style>

<div class="footer">

<strong>TypeGuard AI</strong>

<br>

Behavioral Biometric Authentication System

<br><br>

Powered by TensorFlow • Streamlit • LSTM • GRU

<br><br>

© 2026 Arnav Misra

</div>

""",
            unsafe_allow_html=True,
        )