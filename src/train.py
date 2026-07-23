"""
train.py

Training pipeline for TypeGuard AI.
"""

import pickle
import numpy as np

from src.train_test_split import DatasetSplitter
from src.model import DeepLearningModel

from src.config import (
    EPOCHS,
    BATCH_SIZE,
    OUTPUTS
)


class ModelTrainer:

    def __init__(self, model_name="lstm"):

        self.model_name = model_name.lower()

    def train(self):

        # ---------------------------------
        # Load Dataset
        # ---------------------------------

        splitter = DatasetSplitter()

        (
            X_train,
            X_val,
            X_test,
            y_train,
            y_val,
            y_test
        ) = splitter.split_dataset()

        input_shape = X_train.shape[1:]

        num_classes = len(np.unique(y_train))

        print("\nInput Shape :", input_shape)

        print("Classes :", num_classes)

        # ---------------------------------
        # Build Model
        # ---------------------------------

        builder = DeepLearningModel(
            input_shape,
            num_classes
        )

        if self.model_name == "gru":

            model = builder.build_gru()

        else:

            model = builder.build_lstm()

        callbacks = builder.get_callbacks(self.model_name)

        # ---------------------------------
        # Training
        # ---------------------------------

        print("\nTraining Started...\n")

        history = model.fit(

            X_train,

            y_train,

            validation_data=(X_val, y_val),

            epochs=EPOCHS,

            batch_size=BATCH_SIZE,

            callbacks=callbacks,

            verbose=1

        )

        print("\nTraining Completed!")

        # ---------------------------------
        # Evaluate
        # ---------------------------------

        loss, accuracy = model.evaluate(

            X_test,

            y_test,

            verbose=0

        )

        print("\n==========================")

        print("Test Accuracy :", round(accuracy * 100, 2), "%")

        print("Test Loss :", round(loss, 4))

        print("==========================")

        # ---------------------------------
        # Save History
        # ---------------------------------

        history_path = OUTPUTS / f"{self.model_name}_history.pkl"

        with open(history_path, "wb") as file:

            pickle.dump(history.history, file)

        print("\nTraining history saved.")

        return model


if __name__ == "__main__":

    trainer = ModelTrainer(model_name="lstm")

    trainer.train()