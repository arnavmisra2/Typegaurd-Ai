"""
authentication.py

Authentication Engine for TypeGuard AI
"""

from src.predict import Predictor


class AuthenticationEngine:

    def __init__(self, model_name="lstm", confidence_threshold=40.0):
        self.model_name = model_name.lower()
        self.predictor = Predictor(self.model_name)
        self.confidence_threshold = confidence_threshold

    ##################################################
    # Authenticate User
    ##################################################

    def authenticate(self, sample, claimed_user):

        try:
            prediction = self.predictor.predict(sample)

            predicted_user = prediction["Predicted User"]
            confidence = prediction["Confidence"]

            verified = (
                predicted_user == claimed_user
                and confidence >= self.confidence_threshold
            )

            return {
                "Claimed User": claimed_user,
                "Predicted User": predicted_user,
                "Confidence (%)": confidence,
                "Status": "Authenticated" if verified else "Rejected",
                "Verified": verified,
                "Message": "Access Granted" if verified else "Access Denied"
            }

        except Exception as e:

            return {
                "Claimed User": claimed_user,
                "Predicted User": None,
                "Confidence (%)": 0,
                "Status": "Error",
                "Verified": False,
                "Message": str(e)
            }

    ##################################################
    # Print Authentication Report
    ##################################################

    def print_report(self, result):

        print("\n" + "=" * 60)
        print("TYPEGUARD AI AUTHENTICATION REPORT")
        print("=" * 60)
        print(f"Claimed User   : {result['Claimed User']}")
        print(f"Predicted User : {result['Predicted User']}")
        print(f"Confidence     : {result['Confidence (%)']} %")
        print(f"Status         : {result['Status']}")
        print(f"Message        : {result['Message']}")
        print("=" * 60)


if __name__ == "__main__":

    import numpy as np

    auth = AuthenticationEngine(
        model_name="lstm",
        confidence_threshold=90
    )

    # Dummy sample for testing
    sample = np.random.rand(31)

    result = auth.authenticate(
        sample,
        claimed_user="s001"
    )

    auth.print_report(result)