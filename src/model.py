"""
model.py
--------
Random Forest Classifier with GridSearchCV Hyperparameter Tuning.

Steps (matching workflow diagram):
  1. Train / Test split  — 80 / 20
  2. Base Random Forest  — n_estimators=100
  3. GridSearchCV tuning — n_estimators, max_depth, max_features
  4. Evaluate best model — accuracy, classification report, confusion matrix
  5. Save model          — joblib (models/best_rfc_model.pkl)
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, GridSearchCV, cross_val_score
from sklearn.metrics import (
    accuracy_score, classification_report,
    confusion_matrix, roc_auc_score, roc_curve
)
import joblib

MODEL_PATH    = "models/best_rfc_model.pkl"
METRICS_PATH  = "outputs/metrics.json"
PLOT_DIR      = "outputs/model"
RANDOM_SEED   = 42
TEST_SIZE     = 0.20


# ──────────────────────────────────────────────────────────────────────────────
def train_and_tune(X: pd.DataFrame, y: pd.Series) -> RandomForestClassifier:
    """
    Full training pipeline:
      • Train/Test split
      • Base model evaluation
      • GridSearchCV hyperparameter tuning
      • Final model evaluation & persistence
    """
    os.makedirs("models", exist_ok=True)
    os.makedirs(PLOT_DIR, exist_ok=True)

    print("\n" + "=" * 60)
    print("  MODEL TRAINING & HYPERPARAMETER TUNING")
    print("=" * 60)

    # ── 1. Train / Test Split ─────────────────────────────────────────────────
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_SEED, stratify=y
    )
    print(f"\n  Train samples : {len(X_train):,}  ({(1-TEST_SIZE)*100:.0f}%)")
    print(f"  Test  samples : {len(X_test):,}  ({TEST_SIZE*100:.0f}%)")

    # ── 2. Base Random Forest ─────────────────────────────────────────────────
    print("\n[Model] Training base Random Forest (n_estimators=100) …")
    base_rf = RandomForestClassifier(n_estimators=100, random_state=RANDOM_SEED, n_jobs=-1)
    base_rf.fit(X_train, y_train)
    base_acc = accuracy_score(y_test, base_rf.predict(X_test))
    print(f"  Base model accuracy: {base_acc*100:.2f}%")

    # ── 3. GridSearchCV Hyperparameter Tuning ─────────────────────────────────
    param_grid = {
        "n_estimators": [50, 100, 200],
        "max_depth":    [10, 20, 30],
        "max_features": ["sqrt", "log2"],
        "min_samples_split": [2, 5],
    }
    print(f"\n[Model] GridSearchCV — {_count_combinations(param_grid)} combinations (3-fold CV) …")

    grid_search = GridSearchCV(
        estimator  = RandomForestClassifier(random_state=RANDOM_SEED, n_jobs=-1),
        param_grid = param_grid,
        cv         = 3,
        scoring    = "accuracy",
        verbose    = 1,
        n_jobs     = -1,
    )
    grid_search.fit(X_train, y_train)

    best_params = grid_search.best_params_
    best_rf     = grid_search.best_estimator_
    print(f"\n  Best params: {best_params}")
    print(f"  Best CV accuracy: {grid_search.best_score_*100:.2f}%")

    # ── 4. Evaluate Best Model ────────────────────────────────────────────────
    y_pred     = best_rf.predict(X_test)
    y_prob     = best_rf.predict_proba(X_test)[:, 1]
    test_acc   = accuracy_score(y_test, y_pred)
    auc_score  = roc_auc_score(y_test, y_prob)

    print(f"\n{'='*50}")
    print(f"  TEST SET RESULTS")
    print(f"{'='*50}")
    print(f"  Accuracy   : {test_acc*100:.2f}%")
    print(f"  AUC-ROC    : {auc_score:.4f}")
    print(f"\n{classification_report(y_test, y_pred, target_names=['No Rain','Rain'])}")

    # ── 5. Save metrics JSON ──────────────────────────────────────────────────
    os.makedirs("outputs", exist_ok=True)
    metrics = {
        "base_accuracy":    round(base_acc, 4),
        "best_cv_accuracy": round(grid_search.best_score_, 4),
        "test_accuracy":    round(test_acc, 4),
        "auc_roc":          round(auc_score, 4),
        "best_params":      best_params,
        "n_train":          len(X_train),
        "n_test":           len(X_test),
        "n_features":       X.shape[1],
    }
    with open(METRICS_PATH, "w") as f:
        json.dump(metrics, f, indent=2)
    print(f"\n  Metrics saved → {METRICS_PATH}")

    # ── 6. Plots ──────────────────────────────────────────────────────────────
    _plot_confusion_matrix(y_test, y_pred)
    _plot_roc_curve(y_test, y_prob)
    _plot_feature_importance(best_rf, X.columns)

    # ── 7. Save Best Model ────────────────────────────────────────────────────
    joblib.dump(best_rf, MODEL_PATH)
    print(f"\n  Model saved → {MODEL_PATH}")

    return best_rf


# ──────────────────────────────────────────────────────────────────────────────
def _count_combinations(param_grid: dict) -> int:
    n = 1
    for v in param_grid.values():
        n *= len(v)
    return n


# ──────────────────────────────────────────────────────────────────────────────
def _plot_confusion_matrix(y_test, y_pred) -> None:
    cm = confusion_matrix(y_test, y_pred)
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues",
                xticklabels=["No Rain", "Rain"],
                yticklabels=["No Rain", "Rain"],
                linewidths=1, ax=ax)
    ax.set_ylabel("Actual",    fontsize=12)
    ax.set_xlabel("Predicted", fontsize=12)
    ax.set_title("Confusion Matrix", fontsize=14, fontweight="bold")
    plt.tight_layout()
    fig.savefig(f"{PLOT_DIR}/confusion_matrix.png")
    plt.close(fig)
    print(f"  → confusion_matrix.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _plot_roc_curve(y_test, y_prob) -> None:
    fpr, tpr, _ = roc_curve(y_test, y_prob)
    auc = roc_auc_score(y_test, y_prob)

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.plot(fpr, tpr, color="#5A8DEE", lw=2.5, label=f"AUC = {auc:.4f}")
    ax.plot([0, 1], [0, 1], color="gray", linestyle="--", lw=1.5)
    ax.fill_between(fpr, tpr, alpha=0.15, color="#5A8DEE")
    ax.set_xlabel("False Positive Rate", fontsize=12)
    ax.set_ylabel("True Positive Rate",  fontsize=12)
    ax.set_title("ROC Curve — Random Forest", fontsize=14, fontweight="bold")
    ax.legend(fontsize=12)
    plt.tight_layout()
    fig.savefig(f"{PLOT_DIR}/roc_curve.png")
    plt.close(fig)
    print(f"  → roc_curve.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def _plot_feature_importance(model: RandomForestClassifier, feature_names) -> None:
    importances = pd.Series(model.feature_importances_, index=feature_names)
    top_n = importances.nlargest(15).sort_values()

    fig, ax = plt.subplots(figsize=(9, 6))
    colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(top_n)))
    top_n.plot(kind="barh", ax=ax, color=colors, edgecolor="white")
    ax.set_title("Top 15 Feature Importances (Random Forest)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Importance Score")
    plt.tight_layout()
    fig.savefig(f"{PLOT_DIR}/feature_importance.png")
    plt.close(fig)
    print(f"  → feature_importance.png saved")


# ──────────────────────────────────────────────────────────────────────────────
def load_model(path: str = MODEL_PATH) -> RandomForestClassifier:
    """Load a persisted model from disk."""
    model = joblib.load(path)
    print(f"[Model] Loaded model from {path}")
    return model


# ──────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    from src.data_collection import load_dataset
    from src.preprocessing   import preprocess
    df = load_dataset()
    X, y, scaler, feat_cols = preprocess(df)
    train_and_tune(X, y)
