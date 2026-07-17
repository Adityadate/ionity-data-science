"""
Charging Station Failure Prediction Example
==========================================

This minimal project demonstrates a simple predictive failure model using
random-forest classifiers.  The goal is to show the structure rather than
beat a Kaggle leaderboard - you can replace the synthetic data generation
with your own telemetry files.

Usage
-----
::

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python generate_sample_data.py        # creates data/train.csv & data/test.csv
    python main.py --train data/train.csv --test data/test.csv

The script prints a classification report and stores `predictions.csv`.
"""

from __future__ import annotations

import argparse
import pathlib
from typing import Tuple

import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix


def load_data(path: pathlib.Path) -> pd.DataFrame:
    """Load a CSV file.  Returns a DataFrame."""
    return pd.read_csv(path)


def train_and_evaluate(
    train: pd.DataFrame, test: pd.DataFrame
) -> Tuple[RandomForestClassifier, pd.Series]:
    """Train a random-forest and return predictions."""
    X_train = train.drop(columns=["label"])
    y_train = train["label"]
    X_test = test.drop(columns=["label"])
    y_test = test["label"]

    clf = RandomForestClassifier(n_estimators=200, random_state=42, n_jobs=-1)
    clf.fit(X_train, y_train)
    preds = clf.predict(X_test)

    print("Classification Report")
    print(classification_report(y_test, preds))
    print("Confusion Matrix")
    print(confusion_matrix(y_test, preds))

    return clf, pd.Series(preds, name="prediction")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train simple failure predictor")
    parser.add_argument("--train", type=pathlib.Path, required=True,
                        help="Path to train CSV")
    parser.add_argument("--test", type=pathlib.Path, required=True,
                        help="Path to test CSV")
    parser.add_argument("--output", type=pathlib.Path,
                        default=pathlib.Path("predictions.csv"),
                        help="Output predictions file")

    args = parser.parse_args()

    train_df = load_data(args.train)
    test_df = load_data(args.test)

    clf, preds_series = train_and_evaluate(train_df, test_df)

    preds_series.to_csv(args.output, index=False)

    # Persist the model - useful for later inference
    joblib.dump(clf, pathlib.Path("model.joblib"))
    print(f"Saved model to model.joblib and predictions to {args.output}")
