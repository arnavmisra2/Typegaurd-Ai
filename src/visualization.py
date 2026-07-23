"""
visualization.py

Creates visualizations for TypeGuard AI.
"""

import pickle
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay
from tensorflow.keras.models import load_model
import numpy as np

from src.config import (
    OUTPUTS,
    LSTM_MODEL_PATH,
    GRU_MODEL_PATH,
)

from src.train_test_split import DatasetSplitter


class Visualizer:

    def __init__(self, model_name="lstm"):

        self.model_name = model_name.lower()

    # ------------------------------------
    # Plot Training Accuracy & Loss
    # ------------------------------------

    def plot_history(self):

        history_path = OUTPUTS / f"{self.model_name}_history.pkl"

        with open(history_path, "rb") as file:

            history = pickle.load(file)

        # Accuracy
        plt.figure(figsize=(8,5))

        plt.plot(history["accuracy"], label="Training")

        plt.plot(history["val_accuracy"], label="Validation")

        plt.title("Model Accuracy")

        plt.xlabel("Epoch")

        plt.ylabel("Accuracy")

        plt.legend()

        plt.grid(True)

        plt.savefig(
            OUTPUTS / f"{self.model_name}_accuracy.png",
            dpi=300
        )

        plt.close()

        # Loss
        plt.figure(figsize=(8,5))

        plt.plot(history["loss"], label="Training")

        plt.plot(history["val_loss"], label="Validation")

        plt.title("Model Loss")

        plt.xlabel("Epoch")

        plt.ylabel("Loss")

        plt.legend()

        plt.grid(True)

        plt.savefig(
            OUTPUTS / f"{self.model_name}_loss.png",
            dpi=300
        )

        plt.close()

        print("Training graphs saved.")

    # ------------------------------------
    # Confusion Matrix
    # ------------------------------------

    def plot_confusion_matrix(self):

        splitter = DatasetSplitter()

        (
            X_train,
            X_val,
            X_test,
            y_train,
            y_val,
            y_test
        ) = splitter.split_dataset()

        if self.model_name == "gru":

            model = load_model(GRU_MODEL_PATH)

        else:

            model = load_model(LSTM_MODEL_PATH)

        predictions = np.argmax(
            model.predict(X_test),
            axis=1
        )

        plt.figure(figsize=(14,14))

        ConfusionMatrixDisplay.from_predictions(
            y_test,
            predictions,
            cmap="Blues",
            xticks_rotation=90
        )

        plt.savefig(
            OUTPUTS / f"{self.model_name}_confusion_matrix.png",
            dpi=300
        )

        plt.close()

        print("Confusion matrix saved.")
if __name__ == "__main__":

    visualizer = Visualizer("lstm")

    visualizer.plot_history()

    visualizer.plot_confusion_matrix()