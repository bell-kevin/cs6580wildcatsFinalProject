# CS-6580 Capstone: Seattle Rain Risk Forecaster

## Team
- **Team Name:** Wildcats Data Lab
- **Members & Roles:**
  - Kevin Bell — Project Manager / Data Engineer

## Project Overview
End-to-end data science project to predict whether it will rain in Seattle on a given day. The project uses two open-source datasets that are small enough for GitHub.

## Datasets
1. **Seattle Weather (daily observations)**  
   https://raw.githubusercontent.com/vega/vega-datasets/main/data/seattle-weather.csv
2. **Seattle Weather Hourly Normals (climatology baseline)**  
   https://raw.githubusercontent.com/vega/vega-datasets/main/data/seattle-weather-hourly-normals.csv

Both are free, no API key required, and small.

## Business Question
Can Seattle event managers get an actionable rain-risk signal from recent weather conditions enriched with day-of-year climate normals?

## Repository Structure
- `data/raw`, `data/interim`, `data/processed`
- `docs/`
- `notebooks/`
- `results/`
- `src/`
- `tests/`

## Run
```bash
pip install -r requirements.txt
python -m src.run_pipeline --skip-db
```

## Run with PostgreSQL
```bash
export DATABASE_URL="postgresql+psycopg://postgres:postgres@localhost:5432/cs6580_project"
python -m src.run_pipeline
```

## PostgreSQL Setup (tested)
```bash
apt-get update
apt-get install -y postgresql postgresql-contrib
service postgresql start
sudo -u postgres psql -c "ALTER USER postgres PASSWORD 'postgres';"
sudo -u postgres psql -c "CREATE DATABASE cs6580_project;"
```

## Testing
```bash
pytest -q
```
