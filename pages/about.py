"""
About Page
"""

import streamlit as st

from components.navbar import Navbar
from components.footer import Footer


class AboutPage:

    @staticmethod
    def show():



        st.title("ℹ About TypeGuard AI")

        st.markdown("""

## 🔐 TypeGuard AI

TypeGuard AI is an AI-powered Behavioral Biometric Authentication System
that identifies users using their unique typing patterns.

---

### 🧠 Deep Learning Models

- LSTM
- GRU

---

### 📂 Dataset

DSL Strong Password Dataset

- 51 Users
- 20,400 Samples
- 31 Timing Features

---

### 🚀 Tech Stack

- TensorFlow
- Keras
- Streamlit
- Plotly
- Pandas
- NumPy
- Scikit-Learn

---

### 👨‍💻 Developed By

Arnav Misra

""")

