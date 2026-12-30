"""Choose features, split the data, and build the encoder + scaler."""
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from config import CATEGORICAL, FEATURES, NUMERIC, RANDOM_STATE, TARGET, TEST_SIZE


def split_data(df):
    X = df[FEATURES]  # inputs only: IDs and TWF/HDF/PWF/OSF/RNF are left out
    y = df[TARGET]    # answer: 0 = healthy, 1 = failed
    # stratify=y keeps the same failure percentage in train and test
    return train_test_split(
        X, y, test_size=TEST_SIZE, stratify=y, random_state=RANDOM_STATE
    )


def build_preprocessor():
    return ColumnTransformer([
        # L / M / H -> three 0/1 columns
        ("type", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL),
        # z = (x - mean) / standard deviation
        ("num", StandardScaler(), NUMERIC),
    ])
