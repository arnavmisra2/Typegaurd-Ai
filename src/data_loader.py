"""
data_loader.py

Loads and validates the TypeGuard AI dataset.
"""

import pandas as pd
from src.config import RAW_DATA


class DataLoader:
    """
    Handles loading and basic validation of the dataset.
    """

    def __init__(self, file_path=RAW_DATA):
        self.file_path = file_path
        self.data = None

    def load_data(self):
        """
        Load dataset from CSV.
        """
        self.data = pd.read_csv(self.file_path)

        print("=" * 60)
        print("Dataset Loaded Successfully")
        print("=" * 60)

        return self.data

    def dataset_info(self):
        """
        Display dataset information.
        """
        if self.data is None:
            raise ValueError("Load the dataset first.")

        print("\nDataset Shape")
        print(self.data.shape)

        print("\nColumn Names")
        print(self.data.columns.tolist())

        print("\nData Types")
        print(self.data.dtypes)

    def missing_values(self):
        """
        Check missing values.
        """
        if self.data is None:
            raise ValueError("Load the dataset first.")

        print("\nMissing Values")
        print(self.data.isnull().sum())

    def duplicate_rows(self):
        """
        Count duplicate rows.
        """
        if self.data is None:
            raise ValueError("Load the dataset first.")

        duplicates = self.data.duplicated().sum()

        print(f"\nDuplicate Rows : {duplicates}")

    def class_distribution(self):
        """
        Display number of samples for each user.
        """
        if self.data is None:
            raise ValueError("Load the dataset first.")

        print("\nUser Distribution")

        print(
            self.data["subject"]
            .value_counts()
            .sort_index()
        )

    def statistical_summary(self):
        """
        Statistical summary of numerical columns.
        """
        if self.data is None:
            raise ValueError("Load the dataset first.")

        print("\nStatistical Summary")

        print(self.data.describe())

    def validate(self):
        """
        Perform complete validation.
        """
        self.dataset_info()
        self.missing_values()
        self.duplicate_rows()
        self.class_distribution()
        self.statistical_summary()


if __name__ == "__main__":

    loader = DataLoader()

    loader.load_data()

    loader.validate()