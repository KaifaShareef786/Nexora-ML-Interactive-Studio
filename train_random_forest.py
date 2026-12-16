"""Interactive ML Studio reproducible Random Forest training pipeline.

By default this script generates clearly synthetic classroom data. To train on
approved company data, pass --csv PATH with the documented schema. Never use
confidential records without authorization. Real deployment requires a verified
stockout label and a chronological validation protocol.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split
import joblib

FEATURES = ["avg_daily_demand", "demand_std", "on_hand", "lead_time_days",
            "supplier_reliability", "promotion_pct", "seasonality_index", "demand_trend_pct"]
TARGET = "stockout_within_horizon"

def make_synthetic_data(n: int = 1200, seed: int = 461) -> pd.DataFrame:
    """Generate a seeded teaching dataset; not PND observations."""
    rng = np.random.default_rng(seed)
    demand = np.maximum(3, rng.normal(28, 13, n)).round()
    std = np.maximum(1, demand * rng.uniform(.15, .70, n))
    lead = rng.integers(1, 16, n)
    reliability = rng.uniform(58, 100, n)
    promo = rng.uniform(0, 85, n)
    season = rng.uniform(.65, 1.65, n)
    trend = rng.uniform(-18, 37, n)
    stock = np.maximum(0, demand * lead * rng.uniform(.55, 2.25, n)).round()
    exposure = demand * season * (1 + promo / 180) * (1 + np.maximum(0, trend) / 160) * lead
    exposure += 1.15 * std * np.sqrt(lead)
    score = exposure - stock + (100 - reliability) * .22 + rng.normal(0, demand * .5, n)
    return pd.DataFrame({
        "avg_daily_demand": demand, "demand_std": std, "on_hand": stock,
        "lead_time_days": lead, "supplier_reliability": reliability,
        "promotion_pct": promo, "seasonality_index": season,
        "demand_trend_pct": trend, TARGET: (score > 0).astype(int)
    })

def load_data(csv_path: str | None) -> pd.DataFrame:
    if not csv_path:
        print("Using SYNTHETIC generated data — not PND data.")
        return make_synthetic_data()
    df = pd.read_csv(csv_path)
    missing = sorted(set(FEATURES + [TARGET]) - set(df.columns))
    if missing:
        raise ValueError(f"CSV is missing required columns: {missing}")
    df = df[FEATURES + [TARGET]].dropna().copy()
    if not set(df[TARGET].unique()).issubset({0, 1}):
        raise ValueError(f"{TARGET} must contain binary labels 0 and 1")
    return df

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", help="Authorized CSV with the documented schema")
    parser.add_argument("--out", default="artifacts")
    parser.add_argument("--seed", type=int, default=461)
    args = parser.parse_args()
    df = load_data(args.csv)
    X, y = df[FEATURES], df[TARGET]
    # For a true temporal project, replace this demo split with a chronological
    # split using a timestamp column and rolling-origin validation.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=.25, random_state=args.seed, stratify=y
    )
    model = RandomForestClassifier(n_estimators=300, max_depth=8,
        min_samples_leaf=3, class_weight="balanced", random_state=args.seed,
        n_jobs=-1)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    proba = model.predict_proba(X_test)[:, 1]
    out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "features": FEATURES, "target": TARGET}, out / "interactive-learning-studio_random_forest.joblib")
    metrics = {
        "data_origin": "synthetic" if not args.csv else "user_supplied_authorized_csv",
        "rows": int(len(df)), "train_rows": int(len(X_train)), "test_rows": int(len(X_test)),
        "accuracy": float((pred == y_test).mean()),
        "confusion_matrix": confusion_matrix(y_test, pred).tolist(),
        "classification_report": classification_report(y_test, pred, output_dict=True, zero_division=0),
        "roc_auc": float(roc_auc_score(y_test, proba)) if y_test.nunique() == 2 else None,
        "feature_importance": dict(zip(FEATURES, model.feature_importances_.tolist())),
        "note": "Demonstration metrics only. Synthetic metrics are not evidence of PND performance."
    }
    (out / "metrics.json").write_text(json.dumps(metrics, indent=2))
    pd.DataFrame({"actual": y_test, "predicted": pred, "risk_probability": proba}).to_csv(out / "holdout_predictions.csv", index=False)
    print(json.dumps({k: metrics[k] for k in ["data_origin", "rows", "accuracy", "roc_auc", "confusion_matrix", "note"]}, indent=2))

if __name__ == "__main__":
    main()
