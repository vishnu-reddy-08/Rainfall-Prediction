"""
predict.py
----------
Run inference on unseen weather observations using the trained model.

Example from the workflow diagram:
  Date:     2023-10-27
  Location: New York
  Temp:     18°C
  Humidity: 65%

Output:
  RainTomorrow: Yes! (Prob: 88%)
"""

import sys
import json
import numpy as np
import pandas as pd
import joblib
import os

# Force UTF-8 output on Windows consoles
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

MODEL_PATH        = "models/best_rfc_model.pkl"
SCALER_PATH       = "models/scaler.pkl"
FEATURE_PATH      = "models/feature_columns.pkl"
SCALER_COLS_PATH  = "models/scaler_columns.pkl"

# ── Sample "unseen" observations (matching the workflow diagram) ───────────────
SAMPLE_OBSERVATIONS = [
    {
        "Location":    "New York",
        "MinTemp":     12.0,
        "MaxTemp":     20.0,
        "Rainfall":    0.0,
        "Evaporation": 4.5,
        "Sunshine":    6.0,
        "WindDir":     "SW",
        "WindSpeed":   30.0,
        "Humidity":    65.0,
        "Pressure":    1012.0,
        "Cloud":       6,
        "Temp":        18.0,
        "RainToday":   0,
    },
    {
        "Location":    "Sydney",
        "MinTemp":     8.0,
        "MaxTemp":     18.0,
        "Rainfall":    12.4,
        "Evaporation": 2.1,
        "Sunshine":    2.5,
        "WindDir":     "NE",
        "WindSpeed":   45.0,
        "Humidity":    88.0,
        "Pressure":    1005.0,
        "Cloud":       8,
        "Temp":        13.0,
        "RainToday":   1,
    },
    {
        "Location":    "Perth",
        "MinTemp":     22.0,
        "MaxTemp":     35.0,
        "Rainfall":    0.0,
        "Evaporation": 9.2,
        "Sunshine":    12.0,
        "WindDir":     "E",
        "WindSpeed":   15.0,
        "Humidity":    25.0,
        "Pressure":    1022.0,
        "Cloud":       1,
        "Temp":        32.0,
        "RainToday":   0,
    },
]


# ──────────────────────────────────────────────────────────────────────────────
def predict_single(observation: dict, threshold: float = 0.5) -> dict:
    """
    Predict rainfall for a single weather observation dict.

    Parameters
    ----------
    observation : dict of weather features (no Date, no RainTomorrow)
    threshold   : probability threshold for positive class

    Returns
    -------
    dict with keys: prediction, probability, label
    """
    # Load artifacts
    model        = joblib.load(MODEL_PATH)
    scaler       = joblib.load(SCALER_PATH)
    feature_cols = joblib.load(FEATURE_PATH)
    scaler_cols  = joblib.load(SCALER_COLS_PATH)

    # Build DataFrame
    df = pd.DataFrame([observation])

    # One-hot encode categorical columns
    cat_cols = df.select_dtypes(include=["object"]).columns.tolist()
    df = pd.get_dummies(df, columns=cat_cols, drop_first=True)

    # pandas 3.0 returns bool dtype — cast to int
    bool_cols = df.select_dtypes(include=["bool"]).columns.tolist()
    if bool_cols:
        df[bool_cols] = df[bool_cols].astype(int)

    # Align columns to training schema
    for col in feature_cols:
        if col not in df.columns:
            df[col] = 0
    df = df[feature_cols]

    # Scale only the columns the scaler was fitted on
    df[scaler_cols] = scaler.transform(df[scaler_cols])

    # Predict
    prob       = model.predict_proba(df)[0, 1]
    prediction = int(prob >= threshold)
    label      = "Yes (Rain)" if prediction == 1 else "No (Clear)"

    return {
        "prediction":  prediction,
        "probability": round(float(prob), 4),
        "label":       label,
    }


# ──────────────────────────────────────────────────────────────────────────────
def run_sample_predictions() -> None:
    """Run and pretty-print predictions for all sample observations."""
    print("\n" + "=" * 60)
    print("  RAINFALL PREDICTION — UNSEEN OBSERVATIONS")
    print("=" * 60)

    if not os.path.exists(MODEL_PATH):
        print("[Predict] ⚠  No trained model found. Run main.py first.")
        return

    for i, obs in enumerate(SAMPLE_OBSERVATIONS, 1):
        result = predict_single(obs)
        pct    = round(result["probability"] * 100, 1)
        print(f"\n  Observation #{i}")
        print(f"  Location   : {obs.get('Location', 'N/A')}")
        print(f"  Temp       : {obs.get('Temp', 'N/A')}°C")
        print(f"  Humidity   : {obs.get('Humidity', 'N/A')}%")
        print(f"  Pressure   : {obs.get('Pressure', 'N/A')} hPa")
        print(f"  Cloud      : {obs.get('Cloud', 'N/A')}/8")
        print(f"  ──────────────────────────────────")
        print(f"  RainTomorrow: {result['label']}  (Prob: {pct}%)")


# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    run_sample_predictions()
