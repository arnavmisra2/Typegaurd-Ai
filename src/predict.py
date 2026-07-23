"""
predict.py

Inference pipeline for TypeGuard AI.
"""

import joblib
import numpy as np
import pandas as pd
import tensorflow as tf

try:
    from src.config import (
        SCALER_PATH,
        LABEL_ENCODER_PATH,
        LSTM_MODEL_PATH,
        GRU_MODEL_PATH
    )
except ModuleNotFoundError:
    from config import (
        SCALER_PATH,
        LABEL_ENCODER_PATH,
        LSTM_MODEL_PATH,
        GRU_MODEL_PATH
    )


class Predictor:

    def __init__(self, model_name="lstm"):

        self.model_name = model_name.lower()

        # Load scaler
        self.scaler = joblib.load(SCALER_PATH)

        # Load label encoder
        self.label_encoder = joblib.load(LABEL_ENCODER_PATH)

        # Load model
        if self.model_name == "gru":
            self.model = tf.keras.models.load_model(GRU_MODEL_PATH)
        else:
            self.model = tf.keras.models.load_model(LSTM_MODEL_PATH)

    ####################################################
    # Prepare Input
    ####################################################

    def prepare_input(self, sample):

        sample = np.asarray(sample, dtype=np.float32)

        if sample.shape != (31,):
            raise ValueError(
                f"Expected 31 features but received {sample.shape[0]}"
            )

        # Convert to DataFrame to preserve feature names
        sample_df = pd.DataFrame(
            [sample],
            columns=self.scaler.feature_names_in_
        )

        # Scale
        sample_scaled = self.scaler.transform(sample_df)

        # Reshape for LSTM / GRU
        sample_scaled = sample_scaled.reshape(1, 31, 1)

        return sample_scaled

    ####################################################
    # Predict User
    ####################################################

    def predict(self, sample):

        sample = self.prepare_input(sample)

        probabilities = self.model.predict(
            sample,
            verbose=0
        )[0]

        predicted_index = int(np.argmax(probabilities))

        predicted_user = self.label_encoder.inverse_transform(
            [predicted_index]
        )[0]

        confidence = float(probabilities[predicted_index]) * 100

        return {

            "Predicted User": predicted_user,

            "Confidence": round(confidence, 2),

            "Probabilities": probabilities

        }

    ####################################################
    # Top Predictions
    ####################################################

    def top_predictions(self, sample, top_k=5):

        sample = self.prepare_input(sample)

        probabilities = self.model.predict(
            sample,
            verbose=0
        )[0]

        indices = np.argsort(probabilities)[::-1][:top_k]

        users = self.label_encoder.inverse_transform(indices)

        result = []

        for user, score in zip(users, probabilities[indices]):

            result.append({

                "User": user,

                "Confidence (%)": round(float(score * 100), 2)

            })

        return pd.DataFrame(result)

    ####################################################
    # Verify User
    ####################################################

    def verify_user(self, sample, claimed_user):

        prediction = self.predict(sample)

        verified = (
            prediction["Predicted User"] == claimed_user
        )

        return {

            "Claimed User": claimed_user,

            "Predicted User": prediction["Predicted User"],

            "Confidence (%)": prediction["Confidence"],

            "Verified": verified

        }


####################################################
# Testing
####################################################

if __name__ == "__main__":

    predictor = Predictor("lstm")

    sample = np.array([
        0.1491,0.3979,0.2488,0.1069,0.1674,
        0.0605,0.1169,0.2212,0.1043,0.1417,
        1.1885,1.0468,0.1146,1.6055,1.4909,
        0.1067,0.7590,0.6523,0.1016,0.2136,
        0.1120,0.1349,0.1484,0.0135,0.0932,
        0.3515,0.2583,0.1338,0.3509,0.2171,
        0.0742
    ], dtype=np.float32)

    prediction = predictor.predict(sample)

    print("\nPrediction")
    print(prediction)

    print("\nTop Predictions")
    print(predictor.top_predictions(sample))

    print("\nVerification")
    print(
        predictor.verify_user(
            sample,
            "s002"
        )
    )