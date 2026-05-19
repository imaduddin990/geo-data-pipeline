# Geo Data Pipeline

A production-style geo data engineering pipeline built on Google Cloud VM using Python, PostgreSQL, PostGIS, Docker, and cronjob automation.

This project simulates a real-world spatial ETL workflow including:
- automated data ingestion
- spatial database processing
- logging
- scheduled execution
- cloud deployment

---

# Architecture

Cronjob
   ↓
Python ETL
   ↓
PostgreSQL + PostGIS
   ↓
Logs

---

# Features

- Spatial ETL pipeline
- Dockerised PostgreSQL + PostGIS
- Automated cronjob execution
- Logging system
- Spatial geometry processing
- Cloud VM deployment
- Modular Python project structure

---

# Tech Stack

- Python
- PostgreSQL
- PostGIS
- Docker
- Linux (Debian VM)
- SQLAlchemy
- GeoPandas
- Cronjob

---

# Project Structure

```text
geo-data-pipeline/
├── app/
│   ├── database/
│   ├── etl/
│   ├── logging/
│   └── utils/
├── data/
│   ├── raw/
│   ├── processed/
│   ├── failed/
│   └── archive/
├── logs/
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

# ETL Workflow

1. Fetch geo-related data
2. Save raw response
3. Transform and clean data
4. Insert spatial records into PostGIS
5. Log pipeline execution
6. Automate execution using cronjob

---

# Sample Spatial Query

```sql
SELECT
    location,
    risk_level
FROM spatial_flood_risk_areas
WHERE ST_DWithin(
    geom::geography,
    ST_SetSRID(
        ST_MakePoint(101.5183, 3.0738),
        4326
    )::geography,
    10000
);
```

---

# Setup Instructions

## Clone Repository

```bash
git clone https://github.com/imaduddin990/geo-data-pipeline.git
cd geo-data-pipeline
```

## Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Start PostgreSQL + PostGIS

```bash
docker compose up -d
```

## Run ETL Pipeline

```bash
python -m app.etl.load_spatial_flood_data
```

---

# Future Improvements

- Real-time weather API ingestion
- Telegram alert system
- Streamlit dashboard
- Airflow orchestration
- Data validation layer
- Spatial analytics dashboard
