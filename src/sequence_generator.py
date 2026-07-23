"""
sequence_generator.py

Converts processed data into sequences suitable for LSTM and GRU.
"""

import numpy as np

from src.preprocessing import DataPreprocessor


class SequenceGenerator:

    def __init__(self):
        self.processor = DataPreprocessor()

    def generate_sequences(self):

        # Load processed data
        X, y = self.processor.preprocess()

        # Convert DataFrame to NumPy
        X = X.values

        # -----------------------------------
        # Reshape for LSTM/GRU
        # -----------------------------------
        #
        # Current shape:
        # (20400, 31)
        #
        # Required:
        # (20400, 31, 1)
        #
        # 31 = timesteps
        # 1 = feature per timestep
        #
        # -----------------------------------

        X = X.reshape(X.shape[0], X.shape[1], 1)

        print("\nSequence Generation Completed")

        return X, y

    def summary(self, X, y):

        print("\n========== Sequence Summary ==========")

        print(f"X Shape : {X.shape}")

        print(f"Y Shape : {y.shape}")

        print(f"Timesteps : {X.shape[1]}")

        print(f"Features : {X.shape[2]}")

        print(f"Classes : {len(np.unique(y))}")


if __name__ == "__main__":

    generator = SequenceGenerator()

    X, y = generator.generate_sequences()

    generator.summary(X, y)