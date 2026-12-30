"""Load the CSV and check that it has the columns we need."""
import pandas as pd

from config import DATA_PATH, FEATURES, TARGET


def load_data(path=DATA_PATH):
    # utf-8-sig removes the invisible BOM character at the start of this file
    df = pd.read_csv(path, encoding="utf-8-sig")
    missing = [c for c in FEATURES + [TARGET] if c not in df.columns]
    if missing:
        raise ValueError(f"CSV is missing columns: {missing}")
    return df
