"""
charts.py

Modern Plotly Charts
"""

import plotly.graph_objects as go
import streamlit as st


class Charts:

    @staticmethod
    def confidence_gauge(confidence):

        fig = go.Figure(

            go.Indicator(

                mode="gauge+number",

                value=confidence,

                number={

                    "suffix":"%",

                    "font":{"size":42}

                },

                title={

                    "text":"Authentication Confidence",

                    "font":{"size":22}

                },

                gauge={

                    "axis":{

                        "range":[0,100]

                    },

                    "bar":{

                        "color":"red"

                    },

                    "bgcolor":"black",

                    "borderwidth":2,

                    "bordercolor":"red",

                    "steps":[

                        {

                            "range":[0,50],

                            "color":"#420000"

                        },

                        {

                            "range":[50,80],

                            "color":"#7d0000"

                        },

                        {

                            "range":[80,100],

                            "color":"#ff0000"

                        }

                    ]

                }

            )

        )

        fig.update_layout(

            paper_bgcolor="rgba(0,0,0,0)",

            font={"color":"white"},

            height=350

        )

        st.plotly_chart(

            fig,

            use_container_width=True
        )