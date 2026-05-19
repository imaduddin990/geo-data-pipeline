import os
import requests
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

engine = create_engine(DATABASE_URL)

# Sample flood-related location data
data = [
    {"location": "Shah Alam", "latitude": 3.0738, "longitude": 101.5183, "risk_level": "High"},
    {"location": "Klang", "latitude": 3.0438, "longitude": 101.4453, "risk_level": "High"},
    {"location": "Kajang", "latitude": 2.9935, "longitude": 101.7874, "risk_level": "Medium"},
    {"location": "Johor Bahru", "latitude": 1.4927, "longitude": 103.7414, "risk_level": "Low"},
]

df = pd.DataFrame(data)

with engine.connect() as connection:

    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS flood_risk_areas (
            id SERIAL PRIMARY KEY,
            location VARCHAR(100),
            latitude DOUBLE PRECISION,
            longitude DOUBLE PRECISION,
            risk_level VARCHAR(50)
        );
    """))

    connection.commit()

df.to_sql(
    "flood_risk_areas",
    engine,
    if_exists="append",
    index=False
)

print("Flood risk data inserted successfully!")
