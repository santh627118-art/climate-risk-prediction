import joblib
import numpy as np
from pathlib import Path

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"

model = joblib.load(MODEL_DIR / "climate_risk_model.pkl")
label_encoder = joblib.load(MODEL_DIR / "climate_risk_label_encoder.pkl")

FEATURE_ORDER = [
    'avg_temp', 'max_temp', 'min_temp',
    'avg_rain', 'rain_std', 'total_rain',
    'avg_humidity', 'avg_wind'
]


def predict_climate_risk(features: dict) -> dict:
    X = np.array([[features[k] for k in FEATURE_ORDER]])
    pred_idx = int(model.predict(X)[0])
    proba = model.predict_proba(X)[0]

    return {
        "risk_category": label_encoder.inverse_transform([pred_idx])[0],
        "confidence": float(proba[pred_idx]),
        "probabilities": {
            label_encoder.inverse_transform([i])[0]: float(p)
            for i, p in enumerate(proba)
        }
    }


def predict_from_row(row: dict) -> dict:
    return predict_climate_risk(row)