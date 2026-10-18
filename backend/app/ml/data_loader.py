import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[2] / "datasets" / "processed" / "maharashtra_climate_risk.csv"

_df = pd.read_csv(DATA_PATH)


def get_all_districts():
    """Return sorted list of all districts."""
    return sorted(_df['district'].unique().tolist())


def get_district_stats(district: str):
    """Return average climate stats for a district."""
    row = _df[_df['district'] == district]
    if row.empty:
        return None
    return {
        "district": district,
        "avg_temp": round(row['avg_temp'].mean(), 2),
        "max_temp": round(row['max_temp'].max(), 2),
        "min_temp": round(row['min_temp'].min(), 2),
        "avg_rain": round(row['avg_rain'].mean(), 2),
        "rain_std": round(row['rain_std'].mean(), 2),
        "total_rain": round(row['total_rain'].mean(), 2),
        "avg_humidity": round(row['avg_humidity'].mean(), 2),
        "avg_wind": round(row['avg_wind'].mean(), 2),
    }


def get_all_rows():
    """Return one summary row per district (averaged over years)."""
    summary = _df.groupby('district').agg(
        avg_temp=('avg_temp', 'mean'),
        max_temp=('max_temp', 'max'),
        min_temp=('min_temp', 'min'),
        avg_rain=('avg_rain', 'mean'),
        rain_std=('rain_std', 'mean'),
        total_rain=('total_rain', 'mean'),
        avg_humidity=('avg_humidity', 'mean'),
        avg_wind=('avg_wind', 'mean'),
    ).reset_index()
    return summary.to_dict(orient='records')