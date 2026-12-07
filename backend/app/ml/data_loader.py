import logging
import sys
from pathlib import Path

from sqlalchemy import func
from sqlalchemy.exc import SQLAlchemyError

BACKEND_DIR = Path(__file__).resolve().parents[2]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from setup_db import DistrictRisk, get_session  # noqa: E402

logger = logging.getLogger(__name__)


def _safe_round(value, digits: int = 2):
    return round(float(value), digits) if value is not None else None


def get_all_districts():
    """Return sorted list of all districts from DB."""
    try:
        with get_session() as session:
            results = session.query(DistrictRisk.district).all()
            return sorted([r[0] for r in results if r[0]])
    except SQLAlchemyError:
        logger.exception("Database error in get_all_districts")
        raise
    except Exception:
        logger.exception("Unexpected error in get_all_districts")
        raise


def get_district_stats(district: str):
    """Return climate stats for a single district from DB."""
    try:
        normalized = district.strip()
        with get_session() as session:
            row = (
                session.query(DistrictRisk)
                .filter(func.lower(DistrictRisk.district) == normalized.lower())
                .first()
            )
            if not row:
                return None

            return {
                "district": row.district,
                "avg_temp": _safe_round(row.avg_temp, 2),
                "max_temp": _safe_round(row.max_temp, 2),
                "min_temp": _safe_round(row.min_temp, 2),
                "avg_rain": _safe_round(row.avg_rain, 2),
                "rain_std": _safe_round(row.rain_std, 2),
                "total_rain": _safe_round(row.total_rain, 2),
                "avg_humidity": _safe_round(row.avg_humidity, 2),
                "avg_wind": _safe_round(row.avg_wind, 2),
            }
    except SQLAlchemyError:
        logger.exception("Database error in get_district_stats for district=%r", district)
        raise
    except Exception:
        logger.exception("Unexpected error in get_district_stats for district=%r", district)
        raise


def get_all_rows():
    """Return all districts from DB as a list of dicts."""
    try:
        with get_session() as session:
            rows = session.query(DistrictRisk).order_by(DistrictRisk.district.asc()).all()
            return [
                {
                    "district": r.district,
                    "avg_temp": float(r.avg_temp) if r.avg_temp is not None else None,
                    "max_temp": float(r.max_temp) if r.max_temp is not None else None,
                    "min_temp": float(r.min_temp) if r.min_temp is not None else None,
                    "avg_rain": float(r.avg_rain) if r.avg_rain is not None else None,
                    "rain_std": float(r.rain_std) if r.rain_std is not None else None,
                    "total_rain": float(r.total_rain) if r.total_rain is not None else None,
                    "avg_humidity": float(r.avg_humidity) if r.avg_humidity is not None else None,
                    "avg_wind": float(r.avg_wind) if r.avg_wind is not None else None,
                }
                for r in rows
            ]
    except SQLAlchemyError:
        logger.exception("Database error in get_all_rows")
        raise
    except Exception:
        logger.exception("Unexpected error in get_all_rows")
        raise