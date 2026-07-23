"""
Dashboard Page
"""

from components.navbar import Navbar
from components.dashboard import Dashboard


class DashboardPage:

    @staticmethod
    def show(
        claimed_user,
        predicted_user,
        confidence,
        verified,
        top_predictions,
        model_name
    ):



        logout = Dashboard.show(

            claimed_user=claimed_user,

            predicted_user=predicted_user,

            confidence=confidence,

            verified=verified,

            top_predictions=top_predictions,

            model_name=model_name

        )

        return logout