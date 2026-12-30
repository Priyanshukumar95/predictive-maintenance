"""Run this to see Phase 1 and 2 results: python explore.py"""
from config import NUMERIC, TARGET
from src.data_loader import load_data
from src.preprocessing import build_preprocessor, split_data

df = load_data()
print("Shape (rows, columns):", df.shape)
print("Missing values:", df.isna().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

print("\nFailure count:\n", df[TARGET].value_counts())
print(f"Failure rate: {df[TARGET].mean():.2%}")

print("\nStatistics:\n", df[NUMERIC].describe().T[["mean", "std", "min", "50%", "max"]].round(2))

X_train, X_test, y_train, y_test = split_data(df)
print(f"\nTrain: {len(X_train)} rows, {y_train.sum()} failures")
print(f"Test:  {len(X_test)} rows, {y_test.sum()} failures")

pre = build_preprocessor()
train_ready = pre.fit_transform(X_train)  # learn mean/std from TRAIN only
test_ready = pre.transform(X_test)        # reuse them on test (no leakage)
print("Processed shapes:", train_ready.shape, test_ready.shape)
