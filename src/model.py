"""
model.py

Builds LSTM and GRU models for
TypeGuard AI.
"""

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import (
    LSTM,
    GRU,
    Dense,
    Dropout,
    BatchNormalization
)

from tensorflow.keras.optimizers import Adam

from tensorflow.keras.callbacks import (
    EarlyStopping,
    ReduceLROnPlateau,
    ModelCheckpoint,
)

from src.config import (
    LSTM_UNITS,
    GRU_UNITS,
    LSTM_DROPOUT,
    GRU_DROPOUT,
    LEARNING_RATE,
    LSTM_MODEL_PATH,
    GRU_MODEL_PATH,
)


class DeepLearningModel:

    def __init__(self, input_shape, num_classes):

        self.input_shape = input_shape
        self.num_classes = num_classes

    # ===================================
    # LSTM MODEL
    # ===================================

    def build_lstm(self):

        model = Sequential()

        model.add(
            LSTM(
                LSTM_UNITS,
                return_sequences=True,
                input_shape=self.input_shape
            )
        )

        model.add(BatchNormalization())

        model.add(Dropout(LSTM_DROPOUT))

        model.add(LSTM(64))

        model.add(Dropout(0.3))

        model.add(Dense(64, activation="relu"))

        model.add(Dropout(0.2))

        model.add(Dense(
            self.num_classes,
            activation="softmax"
        ))

        model.compile(

            optimizer=Adam(
                learning_rate=LEARNING_RATE
            ),

            loss="sparse_categorical_crossentropy",

            metrics=["accuracy"]

        )

        return model

    # ===================================
    # GRU MODEL
    # ===================================

    def build_gru(self):

        model = Sequential()

        model.add(
            GRU(
                GRU_UNITS,
                return_sequences=True,
                input_shape=self.input_shape
            )
        )

        model.add(BatchNormalization())

        model.add(Dropout(GRU_DROPOUT))

        model.add(GRU(64))

        model.add(Dropout(0.3))

        model.add(Dense(64, activation="relu"))

        model.add(Dropout(0.2))

        model.add(Dense(
            self.num_classes,
            activation="softmax"
        ))

        model.compile(

            optimizer=Adam(
                learning_rate=LEARNING_RATE
            ),

            loss="sparse_categorical_crossentropy",

            metrics=["accuracy"]

        )

        return model

    # ===================================
    # CALLBACKS
    # ===================================

    def get_callbacks(self, model_name="lstm"):

        if model_name.lower() == "lstm":
            model_path = LSTM_MODEL_PATH
        else:
            model_path = GRU_MODEL_PATH

        callbacks = [

            EarlyStopping(

                monitor="val_loss",

                patience=8,

                restore_best_weights=True

            ),

            ReduceLROnPlateau(

                monitor="val_loss",

                factor=0.5,

                patience=4,

                verbose=1

            ),

            ModelCheckpoint(

                filepath=model_path,

                monitor="val_accuracy",

                save_best_only=True,

                verbose=1

            )

        ]

        return callbacks