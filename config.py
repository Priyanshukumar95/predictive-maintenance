"""All project settings in one place."""
from pathlib import Path

DATA_PATH = Path(__file__).parent / "data" / "ai4i2020.csv"

CATEGORICAL = ["Type"]
NUMERIC = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]",
]
FEATURES = CATEGORICAL + NUMERIC
TARGET = "Machine failure"

TEST_SIZE = 0.2    # 20% of rows are kept aside for testing
RANDOM_STATE = 42  # fixed seed: same split on every run
