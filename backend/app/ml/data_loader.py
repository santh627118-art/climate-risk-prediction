from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from setup_db import DistrictRisk, DATABASE_URL

# Connect to the PostgreSQL Database
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

def get_all_districts():
    """Return sorted list of all districts from DB."""
    session = Session()
    results = session.query(DistrictRisk.district).all()
    session.close()
    return sorted([r[0] for r in results])

def get_district_stats(district: str):
    """Return climate stats for a single district from DB."""
    session = Session()
    row = session.query(DistrictRisk).filter(DistrictRisk.district == district).first()
    session.close()
    
    if not row:
        return None
        
    return {
        "district": row.district,
        "avg_temp": round(row.avg_temp, 2),
        "max_temp": round(row.max_temp, 2),
        "min_temp": round(row.min_temp, 2),
        "avg_rain": round(row.avg_rain, 2),
        "rain_std": round(row.rain_std, 2),
        "total_rain": round(row.total_rain, 2),
        "avg_humidity": round(row.avg_humidity, 2),
        "avg_wind": round(row.avg_wind, 2),
    }

def get_all_rows():
    """Return all districts from DB as a list of dicts."""
    session = Session()
    rows = session.query(DistrictRisk).all()
    session.close()
    
    return [
        {
            "district": r.district,
            "avg_temp": r.avg_temp,
            "max_temp": r.max_temp,
            "min_temp": r.min_temp,
            "avg_rain": r.avg_rain,
            "rain_std": r.rain_std,
            "total_rain": r.total_rain,
            "avg_humidity": r.avg_humidity,
            "avg_wind": r.avg_wind,
        }
        for r in rows
    ]