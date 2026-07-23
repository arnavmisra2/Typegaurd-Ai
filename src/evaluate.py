"""
evaluate.py

Evaluates trained LSTM/GRU models.
"""

import joblib
import numpy as np
import tensorflow as tf

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)

from src.train_test_split import DatasetSplitter
from src.config import (
    LSTM_MODEL_PATH,
    GRU_MODEL_PATH,
    OUTPUTS
)


class ModelEvaluator:

    def __init__(self, model_name="lstm"):

        self.model_name = model_name.lower()

    def evaluate(self):

        splitter = DatasetSplitter()

        (
            X_train,
            X_val,
            X_test,
            y_train,
            y_val,
            y_test
        ) = splitter.split_dataset()

        # -----------------------------
        # Load Model
        # -----------------------------

        if self.model_name == "gru":
            model = tf.keras.models.load_model(GRU_MODEL_PATH)
        else:
            model = tf.keras.models.load_model(LSTM_MODEL_PATH)

        # -----------------------------
        # Prediction
        # -----------------------------

        probabilities = model.predict(X_test)

        predictions = np.argmax(probabilities, axis=1)

        # -----------------------------
        # Metrics
        # -----------------------------

        accuracy = accuracy_score(y_test, predictions)

        precision = precision_score(
            y_test,
            predictions,
            average="weighted"
        )

        recall = recall_score(
            y_test,
            predictions,
            average="weighted"
        )

        f1 = f1_score(
            y_test,
            predictions,
            average="weighted"
        )

        print("\n========== Evaluation ==========\n")

        print(f"Accuracy  : {accuracy:.4f}")
        print(f"Precision : {precision:.4f}")
        print(f"Recall    : {recall:.4f}")
        print(f"F1 Score  : {f1:.4f}")

        # -----------------------------
        # Classification Report
        # -----------------------------

        report = classification_report(
            y_test,
            predictions
        )

        with open(
            OUTPUTS / f"{self.model_name}_classification_report.txt",
            "w"
        ) as file:

            file.write(report)

        # -----------------------------
        # Confusion Matrix
        # -----------------------------

        cm = confusion_matrix(
            y_test,
            predictions
        )

        joblib.dump(
            cm,
            OUTPUTS / f"{self.model_name}_confusion_matrix.pkl"
        )

        print("\nEvaluation Completed.")
if __name__ == "__main__":

    evaluator = ModelEvaluator("lstm")

    evaluator.evaluate()