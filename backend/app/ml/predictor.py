import logging
import math
from pathlib import Path

import joblib
import numpy as np

logger = logging.getLogger(__name__)

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_PATH = MODEL_DIR / "climate_risk_model.pkl"
ENCODER_PATH = MODEL_DIR / "climate_risk_label_encoder.pkl"

if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")
if not ENCODER_PATH.exists():
    raise FileNotFoundError(f"Label encoder file not found: {ENCODER_PATH}")

model = joblib.load(MODEL_PATH)
label_encoder = joblib.load(ENCODER_PATH)
logger.info("Loaded ML model and label encoder from %s", MODEL_DIR)

FEATURE_ORDER = [
    "avg_temp",
    "max_temp",
    "min_temp",
    "avg_rain",
    "rain_std",
    "total_rain",
    "avg_humidity",
    "avg_wind",
]


def predict_climate_risk(features: dict) -> dict:
    """Run XGBoost climate risk prediction for a single feature dictionary."""
    values = []
    for key in FEATURE_ORDER:
        if key not in features or features[key] is None:
            raise ValueError(f"Missing or null required feature: '{key}'")
        val = float(features[key])
        if not math.isfinite(val):
            raise ValueError(f"Non-finite value for feature '{key}': {features[key]}")
        values.append(val)

    try:
        X = np.array([values], dtype=float)
        pred_idx = int(model.predict(X)[0])
        proba = model.predict_proba(X)[0]

        return {
            "risk_category": str(label_encoder.inverse_transform([pred_idx])[0]),
            "confidence": float(proba[pred_idx]),
            "probabilities": {
                str(label_encoder.inverse_transform([i])[0]): float(p)
                for i, p in enumerate(proba)
            },
        }
    except Exception:
        logger.exception("Prediction failed for features=%r", features)
        raise


def predict_from_row(row: dict) -> dict:
    return predict_climate_risk(row)