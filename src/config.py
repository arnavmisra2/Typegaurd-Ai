"""
Configuration file for TypeGuard AI
"""

from pathlib import Path

# ===========================
# Project Paths
# ===========================

BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA = BASE_DIR / "data" / "raw" / "DSL-StrongPasswordData.csv"

PROCESSED_DATA = BASE_DIR / "data" / "processed"

MODELS = BASE_DIR / "models"

OUTPUTS = BASE_DIR / "outputs"

# ===========================
# Dataset
# ===========================

TARGET_COLUMN = "subject"

RANDOM_STATE = 42

TEST_SIZE = 0.20

VALIDATION_SIZE = 0.10

# ===========================
# Sequence Parameters
# ===========================

TIMESTEPS = 31

FEATURES = 1

# ===========================
# Training
# ===========================

EPOCHS = 50

BATCH_SIZE = 32

LEARNING_RATE = 0.001

# ===========================
# LSTM
# ===========================

LSTM_UNITS = 128

LSTM_DROPOUT = 0.3

# ===========================
# GRU
# ===========================

GRU_UNITS = 128

GRU_DROPOUT = 0.3

# ===========================
# Model Saving
# ===========================

LSTM_MODEL_PATH = MODELS / "lstm_model.keras"

GRU_MODEL_PATH = MODELS / "gru_model.keras"

SCALER_PATH = MODELS / "scaler.pkl"

LABEL_ENCODER_PATH = MODELS / "label_encoder.pkl"