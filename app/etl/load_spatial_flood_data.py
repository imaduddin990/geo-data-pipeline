import os
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from app.logging.logger import logger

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

data = [
    {"location": "Shah Alam", "latitude": 3.0738, "longitude": 101.5183, "risk_level": "High"},
    {"location": "Klang", "latitude": 3.0438, "longitude": 101.4453, "risk_level": "High"},
    {"location": "Kajang", "latitude": 2.9935, "longitude": 101.7874, "risk_level": "Medium"},
    {"location": "Johor Bahru", "latitude": 1.4927, "longitude": 103.7414, "risk_level": "Low"},
]

df = pd.DataFrame(data)

with engine.connect() as connection:

    connection.execute(text("""
        CREATE EXTENSION IF NOT EXISTS postgis;
    """))

    connection.execute(text("""
        DROP TABLE IF EXISTS spatial_flood_risk_areas;
    """))

    connection.execute(text("""
        CREATE TABLE spatial_flood_risk_areas (
            id SERIAL PRIMARY KEY,
            location VARCHAR(100) UNIQUE,
            risk_level VARCHAR(50),
            geom GEOMETRY(Point, 4326)
        );
    """))

    for _, row in df.iterrows():

        connection.execute(text("""
            INSERT INTO spatial_flood_risk_areas
            (location, risk_level, geom)

            VALUES (
                :location,
                :risk_level,
                ST_SetSRID(
                    ST_MakePoint(:longitude, :latitude),
                    4326
                )
            );
        """), {
            "location": row["location"],
            "risk_level": row["risk_level"],
            "longitude": row["longitude"],
            "latitude": row["latitude"]
        })

    connection.commit()

logger.info("Spatial flood data inserted successfully!")
print("Spatial flood data inserted successfully!")
