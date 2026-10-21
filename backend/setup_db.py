import pandas as pd
from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. Connect to PostgreSQL 
DATABASE_URL = "postgresql://admin1:1234@127.0.0.1:5432/climate_risk_db?sslmode=disable"
engine = create_engine(DATABASE_URL)
Base = declarative_base()

# 2. Define the Table Structure
class DistrictRisk(Base):
    __tablename__ = 'district_risks'
    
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

# ONLY RUN THIS IF YOU EXECUTE THE FILE DIRECTLY
if __name__ == "__main__":
    # Create the table
    Base.metadata.create_all(engine)
    print("✅ Table created successfully!")

    # Load CSV data and push to DB
    print("⏳ Loading data from CSV...")
    df = pd.read_csv('datasets/processed/maharashtra_climate_risk.csv')

    # Get one average row per district
    district_summary = df.groupby('district').agg(
        avg_temp=('avg_temp', 'mean'),
        max_temp=('max_temp', 'max'),
        min_temp=('min_temp', 'min'),
        avg_rain=('avg_rain', 'mean'),
        rain_std=('rain_std', 'mean'),
        total_rain=('total_rain', 'mean'),
        avg_humidity=('avg_humidity', 'mean'),
        avg_wind=('avg_wind', 'mean')
    ).reset_index()

    # Insert into database
    Session = sessionmaker(bind=engine)
    session = Session()

    for _, row in district_summary.iterrows():
        record = DistrictRisk(
            district=row['district'],
            avg_temp=row['avg_temp'],
            max_temp=row['max_temp'],
            min_temp=row['min_temp'],
            avg_rain=row['avg_rain'],
            rain_std=row['rain_std'],
            total_rain=row['total_rain'],
            avg_humidity=row['avg_humidity'],
            avg_wind=row['avg_wind']
        )
        session.add(record)

    session.commit()
    print(f"✅ Inserted {len(district_summary)} districts into the database!")