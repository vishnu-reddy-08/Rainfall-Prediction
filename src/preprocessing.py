"""
preprocessing.py
----------------
Data Cleaning & Feature Engineering for the Rainfall Prediction project.

Steps (matching the workflow diagram):
  1. Handle missing values  — mean imputation (SimpleImputer)
  2. Outlier removal        — IQR method
  3. One-hot encoding       — pandas.get_dummies
  4. Feature scaling        — StandardScaler
"""

import os
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
import joblib

SCALER_PATH   = "models/scaler.pkl"
FEATURE_PATH  = "models/feature_columns.pkl"
SCALER_COLS_PATH = "models/scaler_columns.pkl"


# ──────────────────────────────────────────────────────────────────────────────
def preprocess(
    df: pd.DataFrame,
    fit: bool = True,
    scaler: StandardScaler = None,
    feature_cols: list = None,
) -> tuple[pd.DataFrame, list, StandardScaler]:
    """
    Full preprocessing pipeline.

    Parameters
    ----------
    df          : Raw dataframe
    fit         : If True, fit imputer/scaler (training). If False, transform only (inference).
    scaler      : Pre-fitted scaler (used when fit=False)
    feature_cols: Expected feature columns (used when fit=False)

    Returns
    -------
    X_scaled    : Preprocessed feature matrix (DataFrame)
    y           : Target series
    scaler      : Fitted StandardScaler
    """
    print("\n[Preprocessing] Starting pipeline …")
    df = df.copy()

    # ── 1. Drop non-feature columns ──────────────────────────────────────────
    drop_cols = ["Date"]
    df = df.drop(columns=[c for c in drop_cols if c in df.columns])

    # ── 2. Separate target ────────────────────────────────────────────────────
    y = df["RainTomorrow"].copy()
    df = df.drop(columns=["RainTomorrow"])

    # ── 3. Handle missing values — numeric (mean imputation) ─────────────────
    num_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    if fit:
        imputer = SimpleImputer(strategy="mean")
        df[num_cols] = imputer.fit_transform(df[num_cols])
    else:
        imputer = SimpleImputer(strategy="mean")
        df[num_cols] = imputer.fit_transform(df[num_cols])   # refit on inference batch
    print(f"  ✔ Missing values imputed (mean) for {len(num_cols)} numeric columns")

    # ── 4. Handle missing values — categorical (mode imputation) ──────────────
    cat_cols = df.select_dtypes(include=["object", "category"]).columns.tolist()
    for col in cat_cols:
        mode_val = df[col].mode()
        if not mode_val.empty:
            df[col] = df[col].fillna(mode_val[0])   # pandas 3.0 CoW-safe
    print(f"  ✔ Categorical NaNs filled (mode) for {len(cat_cols)} columns")

    # ── 5. Outlier removal (IQR) — only during training ───────────────────────
    n_before = len(df)
    if fit:
        mask = pd.Series([True] * len(df), index=df.index)
        for col in num_cols:
            Q1, Q3 = df[col].quantile(0.25), df[col].quantile(0.75)
            IQR = Q3 - Q1
            col_mask = (df[col] >= Q1 - 1.5 * IQR) & (df[col] <= Q3 + 1.5 * IQR)
            mask &= col_mask
        df = df[mask]
        y  = y[mask]
        print(f"  ✔ Outlier removal (IQR): {n_before - len(df)} rows removed → {len(df)} rows remain")

    # ── 6. One-hot encoding ───────────────────────────────────────────────────
    df = pd.get_dummies(df, columns=cat_cols, drop_first=True)
    # pandas 3.0 returns bool dtype for dummies — cast to int so scaler works
    bool_cols = df.select_dtypes(include=["bool"]).columns.tolist()
    if bool_cols:
        df[bool_cols] = df[bool_cols].astype(int)
    print(f"  ✔ One-hot encoding: {df.shape[1]} features after encoding")

    # ── 7. Align columns with training schema (inference only) ────────────────
    if not fit and feature_cols is not None:
        # Add missing columns (with 0) and drop extra columns
        for col in feature_cols:
            if col not in df.columns:
                df[col] = 0
        df = df[feature_cols]

    # ── 8. Feature Scaling ────────────────────────────────────────────────────
    cols_to_scale = df.select_dtypes(include=[np.number]).columns.tolist()
    if fit:
        scaler = StandardScaler()
        df[cols_to_scale] = scaler.fit_transform(df[cols_to_scale])
        # Persist scaler, scaler columns & feature list
        os.makedirs("models", exist_ok=True)
        joblib.dump(scaler,       SCALER_PATH)
        joblib.dump(cols_to_scale, SCALER_COLS_PATH)
        joblib.dump(list(df.columns), FEATURE_PATH)
        print(f"  ✔ StandardScaler fitted and saved → {SCALER_PATH}")
    else:
        df[cols_to_scale] = scaler.transform(df[cols_to_scale])
        print(f"  ✔ Features scaled with loaded scaler")

    feature_col_list = list(df.columns)
    print(f"  ✔ Final feature matrix shape: {df.shape}")
    return df, y, scaler, feature_col_list


# ──────────────────────────────────────────────────────────────────────────────
def load_scaler_and_features():
    """Load persisted scaler, feature column list, and scaler column list."""
    scaler       = joblib.load(SCALER_PATH)
    feature_cols = joblib.load(FEATURE_PATH)
    scaler_cols  = joblib.load(SCALER_COLS_PATH)
    return scaler, feature_cols, scaler_cols


# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    from src.data_collection import load_dataset
    df = load_dataset()
    X, y, scaler, feat_cols = preprocess(df)
    print(f"\nTarget distribution:\n{y.value_counts()}")
