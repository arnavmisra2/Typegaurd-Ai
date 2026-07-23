"""
Login Page
"""

import streamlit as st

from components.navbar import Navbar
from components.login_card import LoginCard


class LoginPage:

    @staticmethod
    def show():


        username, password, phrase, model, login = LoginCard.show()

        return (
            username,
            password,
            phrase,
            model,
            login
        )