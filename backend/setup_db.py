import logging
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import Column, Float, Integer, String, create_engine, text
from sqlalchemy.engine import make_url
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()

logger = logging.getLogger(__name__)

LOCAL_DEFAULT_DATABASE_URL = "postgresql://admin1:1234@127.0.0.1:5432/climate_risk_db?sslmode=disable"
CSV_PATH = Path(__file__).resolve().parent / "datasets" / "processed" / "maharashtra_climate_risk.csv"

Base = declarative_base()


# 2. Define the Table Structure
class DistrictRisk(Base):
    __tablename__ = "district_risks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    district = Column(String(100), unique=True, nullable=False)
    avg_temp = Column(Float)
    max_temp = Column(Float)
    min_temp = Column(Float)
    avg_rain = Column(Float)
    rain_std = Column(Float)
    total_rain = Column(Float)
    avg_humidity = Column(Float)
    avg_wind = Column(Float)


def get_database_url() -> str:
    """Resolve and normalize DATABASE_URL from environment or local dev fallback."""
    raw_url = os.getenv("DATABASE_URL", "").strip()
    if not raw_url:
        if os.getenv("RENDER"):
            raise RuntimeError(
                "DATABASE_URL environment variable is missing in Render. "
                "Add DATABASE_URL in Render Dashboard -> Service -> Environment."
            )
        raw_url = LOCAL_DEFAULT_DATABASE_URL

    # SQLAlchemy 2.0 requires 'postgresql://' rather than legacy 'postgres://'
    if raw_url.startswith("postgres://"):
        raw_url = "postgresql://" + raw_url[len("postgres://"):]

    return raw_url


def get_safe_db_label(db_url: str) -> str:
    """Return a sanitized database URL string with the password masked."""
    try:
        return make_url(db_url).render_as_string(hide_password=True)
    except Exception:
        return "<unparseable database URL>"


_engine = None
_SessionLocal = None


def get_engine():
    """Return a lazily initialized SQLAlchemy engine with pool health checks."""
    global _engine
    if _engine is None:
        db_url = get_database_url()
        logger.info("Initializing PostgreSQL engine for %s", get_safe_db_label(db_url))
        _engine = create_engine(
            db_url,
            pool_pre_ping=True,
            pool_recycle=300,
        )
    return _engine


def get_session_local():
    """Return a lazily initialized sessionmaker bound to the active engine."""
    global _SessionLocal
    if _SessionLocal is None:
        _SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=get_engine())
    return _SessionLocal


def get_session():
    """Create a new database session."""
    return get_session_local()()


def init_db(seed_if_empty: bool = True) -> dict:
    """Verify DB connectivity, ensure tables exist, and seed district data if empty."""
    eng = get_engine()
    with eng.connect() as conn:
        conn.execute(text("SELECT 1"))

    Base.metadata.create_all(bind=eng)

    with get_session() as session:
        existing_count = session.query(DistrictRisk).count()
        if existing_count > 0 or not seed_if_empty:
            logger.info("Database ready: district_risks has %d rows.", existing_count)
            return {"status": "ready", "rows": existing_count, "seeded": False}

        if not CSV_PATH.exists():
            raise FileNotFoundError(f"Seed CSV dataset not found at: {CSV_PATH}")

        logger.info("district_risks table is empty. Seeding from %s...", CSV_PATH)
        df = pd.read_csv(CSV_PATH)

        district_summary = df.groupby("district").agg(
            avg_temp=("avg_temp", "mean"),
            max_temp=("max_temp", "max"),
            min_temp=("min_temp", "min"),
            avg_rain=("avg_rain", "mean"),
            rain_std=("rain_std", "mean"),
            total_rain=("total_rain", "mean"),
            avg_humidity=("avg_humidity", "mean"),
            avg_wind=("avg_wind", "mean"),
        ).reset_index()

        try:
            for _, row in district_summary.iterrows():
                record = DistrictRisk(
                    district=str(row["district"]),
                    avg_temp=float(row["avg_temp"]),
                    max_temp=float(row["max_temp"]),
                    min_temp=float(row["min_temp"]),
                    avg_rain=float(row["avg_rain"]),
                    rain_std=float(row["rain_std"]),
                    total_rain=float(row["total_rain"]),
                    avg_humidity=float(row["avg_humidity"]),
                    avg_wind=float(row["avg_wind"]),
                )
                session.add(record)

            session.commit()
        except SQLAlchemyError:
            session.rollback()
            raise

        inserted = len(district_summary)
        logger.info("Seeded %d districts into district_risks.", inserted)
        return {"status": "seeded", "rows": inserted, "seeded": True}


# ONLY RUN THIS IF YOU EXECUTE THE FILE DIRECTLY
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    result = init_db(seed_if_empty=True)
    print(f"Database initialization complete: {result}")