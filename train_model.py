"""Train the logistic-regression rain classifier used by app.py."""

import sys

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

FEATURES = ["Temperature", "Humidity"]
TARGET = "Rain"
DATA_PATH = "data/city_weather_augmented.csv"
MODEL_PATH = "models/model_city.pkl"
SEED = 42


def train(df, seed=SEED):
    """Fit the model on a stratified 80/20 split and return (model, accuracy, report)."""
    missing = [c for c in FEATURES + [TARGET] if c not in df.columns]
    if missing:
        raise ValueError(f"Dataset is missing columns: {missing}")

    X, y = df[FEATURES], df[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=seed, stratify=y
    )
    model = LogisticRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    return model, accuracy_score(y_test, y_pred), classification_report(y_test, y_pred)


def main():
    try:
        df = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        sys.exit(f"Error: {DATA_PATH} not found. Run prepare_data.py first.")

    print(f"Dataset shape: {df.shape}")
    model, accuracy, report = train(df)
    print(f"Held-out accuracy: {accuracy * 100:.2f}%")
    print("\nClassification report:\n", report)
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")


if __name__ == "__main__":
    main()
