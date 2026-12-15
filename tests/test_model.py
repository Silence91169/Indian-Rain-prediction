from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pytest

from train_model import FEATURES, train

ROOT = Path(__file__).resolve().parents[1]


def synthetic_frame(n=400, seed=0):
    rng = np.random.default_rng(seed)
    humidity = rng.uniform(30, 100, n)
    temp = rng.uniform(18, 40, n)
    rain = ((humidity > 70) & (temp < 32)).astype(int)
    return pd.DataFrame({"Temperature": temp, "Humidity": humidity, "Rain": rain})


def test_train_learns_a_separable_rule():
    _model, accuracy, _report = train(synthetic_frame())
    assert accuracy > 0.8


def test_train_is_deterministic():
    df = synthetic_frame()
    assert train(df)[1] == train(df)[1]


def test_train_rejects_missing_columns():
    with pytest.raises(ValueError, match="missing columns"):
        train(pd.DataFrame({"Temperature": [1.0]}))


def test_committed_model_artifact_predicts_probabilities():
    model = joblib.load(ROOT / "models" / "model_city.pkl")
    proba = model.predict_proba(pd.DataFrame([[25.0, 85.0], [38.0, 30.0]], columns=FEATURES))
    assert proba.shape == (2, 2)
    assert np.allclose(proba.sum(axis=1), 1.0)
