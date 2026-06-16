"""
main.py
-------
Orchestrator — runs the full Rainfall Prediction ML pipeline end-to-end:

  1.  Data Collection     → generate / load rainfall.csv
  2.  EDA                 → generate plots in outputs/eda/
  3.  Preprocessing       → clean, impute, encode, scale
  4.  Model Training      → base Random Forest
  5.  Hyperparameter Tuning → GridSearchCV
  6.  Evaluate & Save     → models/best_rfc_model.pkl
  7.  Inference Demo      → predict on sample unseen observations

Usage:
  python main.py
  python main.py --skip-eda        # skip EDA (faster)
  python main.py --samples 10000   # custom dataset size
"""

import argparse
import time
import os
import sys

# Force UTF-8 output on Windows consoles
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Make sure src/ and api/ are importable from project root
sys.path.insert(0, os.path.dirname(__file__))


def banner(title: str) -> None:
    width = 62
    sep = "=" * (width + 2)
    print(f"\n{sep}")
    print(f"  {title}")
    print(sep)


def main(skip_eda: bool = False, n_samples: int = 5000) -> None:
    start = time.time()

    banner("RAINFALL PREDICTION — FULL ML PIPELINE")
    print(f"  Dataset size : {n_samples:,} rows")
    print(f"  Skip EDA     : {skip_eda}")

    # ── Step 1: Data Collection ───────────────────────────────────────────────
    banner("STEP 1 — DATA COLLECTION")
    from src.data_collection import generate_dataset, load_dataset

    csv_path = "data/rainfall.csv"
    if not os.path.exists(csv_path):
        df = generate_dataset(n_samples=n_samples, save_path=csv_path)
    else:
        df = load_dataset(csv_path)

    print(f"  Shape        : {df.shape}")
    print(f"  Columns      : {list(df.columns)}")
    print(f"  Rain Tomorrow distribution:\n"
          f"    No Rain: {(df['RainTomorrow']==0).sum():,}  |"
          f"  Rain: {(df['RainTomorrow']==1).sum():,}")

    # ── Step 2: EDA ───────────────────────────────────────────────────────────
    if not skip_eda:
        banner("STEP 2 — EXPLORATORY DATA ANALYSIS")
        from src.eda import run_eda
        run_eda(df)

    # ── Step 3: Preprocessing ─────────────────────────────────────────────────
    banner("STEP 3 — DATA PREPROCESSING")
    from src.preprocessing import preprocess
    X, y, scaler, feature_cols = preprocess(df, fit=True)
    print(f"  Feature matrix : {X.shape}")
    print(f"  Target counts  : No Rain={int((y==0).sum()):,}  Rain={int((y==1).sum()):,}")

    # ── Step 4 + 5: Train & Tune ──────────────────────────────────────────────
    banner("STEP 4 + 5 — RANDOM FOREST + GRIDSEARCHCV TUNING")
    from src.model import train_and_tune
    best_model = train_and_tune(X, y)

    # ── Step 6: Inference on Unseen Data ──────────────────────────────────────
    banner("STEP 6 — PREDICT UNSEEN OBSERVATIONS")
    from src.predict import run_sample_predictions
    run_sample_predictions()

    # ── Done ──────────────────────────────────────────────────────────────────
    elapsed = time.time() - start
    banner("✅  PIPELINE COMPLETE")
    print(f"  Total time: {elapsed:.1f}s")
    print(f"\n  Artifacts generated:")
    print(f"    📁 data/rainfall.csv")
    print(f"    📁 models/best_rfc_model.pkl")
    print(f"    📁 models/scaler.pkl")
    print(f"    📁 outputs/eda/    (EDA plots)")
    print(f"    📁 outputs/model/  (confusion matrix, ROC, feature importance)")
    print(f"    📄 outputs/metrics.json")
    print(f"\n  To serve the prediction API:")
    print(f"    uvicorn api.app:app --reload")
    print(f"    → Swagger UI: http://localhost:8000/docs")


# ── CLI ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Rainfall Prediction ML Pipeline")
    parser.add_argument("--skip-eda", action="store_true",
                        help="Skip EDA step (saves time)")
    parser.add_argument("--samples",  type=int, default=5000,
                        help="Number of synthetic data rows to generate (default: 5000)")
    args = parser.parse_args()
    main(skip_eda=args.skip_eda, n_samples=args.samples)
