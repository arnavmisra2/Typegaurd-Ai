"""
preprocessing.py
"""

import joblib

from sklearn.preprocessing import LabelEncoder

from src.config import LABEL_ENCODER_PATH
from src.data_loader import DataLoader


class DataPreprocessor:

    def __init__(self):
        self.label_encoder = LabelEncoder()

    def preprocess(self):

        loader = DataLoader()
        df = loader.load_data()

        print("Loading dataset...")

        df = df.drop(columns=["sessionIndex", "rep"])

        y = self.label_encoder.fit_transform(df["subject"])

        joblib.dump(
            self.label_encoder,
            LABEL_ENCODER_PATH
        )

        X = df.drop(columns=["subject"])

        print("Preprocessing completed.")

        return X, y