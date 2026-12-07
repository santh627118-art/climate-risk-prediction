from fastapi.middleware.cors import CORSMiddleware
from app.ml.data_loader import get_all_districts, get_district_stats, get_all_rows
from app.ml.predictor import predict_climate_risk, predict_from_row
from fastapi import HTTPException
from app.ml.data_loader import get_all_districts, get_district_stats
from fastapi import FastAPI
from pydantic import BaseModel
from app.ml.predictor import predict_climate_risk

app = FastAPI(
    title="Climate Risk Prediction API",
    description="AI-based climate risk prediction for Maharashtra districts",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "https://climate-risk-prediction-3.onrender.com"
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
    return predict_climate_risk(data.model_dump())

@app.get("/api/districts")
def districts():
    return {"districts": get_all_districts()}

@app.get("/api/district/{name}")
def district_stats(name: str):
    stats = get_district_stats(name)
    if stats is None:
        raise HTTPException(status_code=404, detail="District not found")
    return stats
@app.get("/api/predictions")
def all_predictions():
    rows = get_all_rows()
    results = []
    for r in rows:
        pred = predict_from_row(r)
        results.append({
            "district": r['district'],
            "risk_category": pred['risk_category'],
            "confidence": pred['confidence'],
            "probabilities": pred['probabilities'],
        })
    results.sort(key=lambda x: x['confidence'], reverse=True)
    return {"count": len(results), "predictions": results}
    
@app.get("/api/climate-stats")
def climate_stats():
    rows = get_all_rows()
    return {"stats": rows}
