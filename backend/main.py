from contextlib import asynccontextmanager
import logging
import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BACKEND_DIR = Path(__file__).resolve().parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.ml.data_loader import get_all_districts, get_all_rows, get_district_stats
from app.ml.predictor import predict_climate_risk, predict_from_row
from setup_db import init_db

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Ensure DB tables exist and seed Maharashtra district data if empty on startup."""
    try:
        status = init_db(seed_if_empty=True)
        logger.info("Startup DB initialization result: %s", status)
    except RuntimeError as exc:
        logger.error("Startup DB configuration error: %s", exc)
    except Exception:
        logger.exception("Startup DB initialization failed")
    yield


app = FastAPI(
    title="Climate Risk Prediction API",
    description="AI-based climate risk prediction for Maharashtra districts",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://climate-risk-prediction-3.onrender.com",
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "http://localhost:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ClimateInput(BaseModel):
    avg_temp: float
    max_temp: float
    min_temp: float
    avg_rain: float
    rain_std: float
    total_rain: float
    avg_humidity: float
    avg_wind: float


@app.get("/")
def root():
    return {"message": "Climate Risk API is running!"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/api/predict")
def predict(data: ClimateInput):
    try:
        return predict_climate_risk(data.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Error in /api/predict")
        raise HTTPException(status_code=500, detail="Prediction failed.") from exc


@app.get("/api/districts")
def districts():
    try:
        return {"districts": get_all_districts()}
    except RuntimeError as exc:
        logger.error("Configuration error in /api/districts: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Error in /api/districts")
        raise HTTPException(status_code=500, detail="Failed to fetch districts from database.") from exc


@app.get("/api/district/{name}")
def district_stats(name: str):
    try:
        stats = get_district_stats(name)
        if stats is None:
            raise HTTPException(status_code=404, detail="District not found")
        return stats
    except HTTPException:
        raise
    except RuntimeError as exc:
        logger.error("Configuration error in /api/district/%s: %s", name, exc)
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Error in /api/district/%s", name)
        raise HTTPException(status_code=500, detail="Failed to fetch district stats from database.") from exc


@app.get("/api/predictions")
def all_predictions():
    try:
        rows = get_all_rows()
        results = []
        for r in rows:
            pred = predict_from_row(r)
            results.append(
                {
                    "district": r["district"],
                    "risk_category": pred["risk_category"],
                    "confidence": pred["confidence"],
                    "probabilities": pred["probabilities"],
                }
            )
        results.sort(key=lambda x: x["confidence"], reverse=True)
        return {"count": len(results), "predictions": results}
    except RuntimeError as exc:
        logger.error("Configuration error in /api/predictions: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except ValueError as exc:
        logger.exception("Invalid climate row data in /api/predictions")
        raise HTTPException(status_code=500, detail=f"Invalid climate record data: {exc}") from exc
    except Exception as exc:
        logger.exception("Error in /api/predictions")
        raise HTTPException(status_code=500, detail="Failed to generate predictions.") from exc


@app.get("/api/climate-stats")
def climate_stats():
    try:
        rows = get_all_rows()
        return {"stats": rows}
    except RuntimeError as exc:
        logger.error("Configuration error in /api/climate-stats: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        logger.exception("Error in /api/climate-stats")
        raise HTTPException(status_code=500, detail="Failed to fetch climate stats from database.") from exc
