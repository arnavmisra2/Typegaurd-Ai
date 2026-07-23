"""
train_test_split.py
"""

import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from src.preprocessing import DataPreprocessor
from src.config import SCALER_PATH


class DatasetSplitter:

    def __init__(self):

        self.processor = DataPreprocessor()

    def split_dataset(self):

        X, y = self.processor.preprocess()

        # -----------------------
        # First split
        # -----------------------

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=42,
            stratify=y
        )

        X_train, X_val, y_train, y_val = train_test_split(
            X_train,
            y_train,
            test_size=0.10,
            random_state=42,
            stratify=y_train
        )

        # -----------------------
        # Fit scaler ONLY on train
        # -----------------------

        scaler = StandardScaler()

        X_train = scaler.fit_transform(X_train)

        X_val = scaler.transform(X_val)

        X_test = scaler.transform(X_test)

        joblib.dump(
            scaler,
            SCALER_PATH
        )

        # -----------------------
        # reshape
        # -----------------------

        X_train = X_train.reshape(X_train.shape[0], 31, 1)

        X_val = X_val.reshape(X_val.shape[0], 31, 1)

        X_test = X_test.reshape(X_test.shape[0], 31, 1)

        return (

            X_train,
            X_val,
            X_test,

            y_train,
            y_val,
            y_test

        )