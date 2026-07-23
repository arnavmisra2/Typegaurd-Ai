"""
charts.py

Modern Plotly Charts
for TypeGuard AI
"""

import pickle

import plotly.graph_objects as go
import streamlit as st

from src.config import OUTPUTS


class Charts:

    ####################################################
    # Confidence Gauge
    ####################################################

    @staticmethod
    def confidence_gauge(confidence):

        fig = go.Figure(
            go.Indicator(

                mode="gauge+number",

                value=confidence,

                number={
                    "suffix": "%",
                    "font": {"size": 42}
                },

                title={
                    "text": "Authentication Confidence",
                    "font": {"size": 24}
                },

                gauge={

                    "axis": {
                        "range": [0, 100]
                    },

                    "bar": {
                        "color": "#ff2b2b"
                    },

                    "bgcolor": "#101010",

                    "borderwidth": 2,

                    "bordercolor": "#ff2b2b",

                    "steps": [

                        {
                            "range": [0, 40],
                            "color": "#3a0000"
                        },

                        {
                            "range": [40, 70],
                            "color": "#730000"
                        },

                        {
                            "range": [70, 100],
                            "color": "#ff2b2b"
                        }

                    ]

                }

            )
        )

        fig.update_layout(

            height=350,

            paper_bgcolor="rgba(0,0,0,0)",

            font=dict(color="white")

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    ####################################################
    # Model Comparison
    ####################################################

    @staticmethod
    def model_comparison(
        lstm_accuracy,
        gru_accuracy
    ):

        fig = go.Figure()

        fig.add_trace(

            go.Bar(

                x=["LSTM", "GRU"],

                y=[
                    lstm_accuracy,
                    gru_accuracy
                ],

                text=[
                    f"{lstm_accuracy:.2f}%",
                    f"{gru_accuracy:.2f}%"
                ],

                textposition="outside",

                marker_color=[
                    "#ff2b2b",
                    "#960000"
                ]

            )

        )

        fig.update_layout(

            title="Model Accuracy Comparison",

            yaxis_title="Accuracy (%)",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font=dict(color="white"),

            height=420

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    ####################################################
    # Training Accuracy Curve
    ####################################################

    @staticmethod
    def accuracy_curve(model_name="lstm"):

        history_file = OUTPUTS / f"{model_name}_history.pkl"

        with open(history_file, "rb") as file:
            history = pickle.load(file)

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                y=history["accuracy"],

                mode="lines",

                name="Training",

                line=dict(
                    color="#ff2b2b",
                    width=3
                )

            )

        )

        fig.add_trace(

            go.Scatter(

                y=history["val_accuracy"],

                mode="lines",

                name="Validation",

                line=dict(
                    color="#ffffff",
                    width=3
                )

            )

        )

        fig.update_layout(

            title="Training Accuracy",

            xaxis_title="Epoch",

            yaxis_title="Accuracy",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font=dict(color="white"),

            height=420

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    ####################################################
    # Training Loss Curve
    ####################################################

    @staticmethod
    def loss_curve(model_name="lstm"):

        history_file = OUTPUTS / f"{model_name}_history.pkl"

        with open(history_file, "rb") as file:
            history = pickle.load(file)

        fig = go.Figure()

        fig.add_trace(

            go.Scatter(

                y=history["loss"],

                mode="lines",

                name="Training",

                line=dict(
                    color="#ff2b2b",
                    width=3
                )

            )

        )

        fig.add_trace(

            go.Scatter(

                y=history["val_loss"],

                mode="lines",

                name="Validation",

                line=dict(
                    color="#ffffff",
                    width=3
                )

            )

        )

        fig.update_layout(

            title="Training Loss",

            xaxis_title="Epoch",

            yaxis_title="Loss",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            font=dict(color="white"),

            height=420

        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )