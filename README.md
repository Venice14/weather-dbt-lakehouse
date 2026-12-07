# Modern Data Stack: Weather Lakehouse & BI Dashboard

🚀 **[View Live Interactive Dashboard](https://weather-dbt-lakehouse-uzvjbaiosvvu5cgsxm4vjj.streamlit.app/)**

An end-to-end data engineering and analytics project demonstrating the full modern data lifecycle—from API ingestion and columnar Parquet storage to dbt SQL modeling, automated data quality tests, GitHub Actions CI/CD, and an interactive Streamlit BI dashboard.

## Architecture
1. **Extract & Load (`load_duckdb.py`):** Pulls live 7-day hourly weather forecasts for Guinobatan, Legazpi, and Manila from the Open-Meteo REST API into a Parquet data lake (`raw_weather_hourly.parquet`).
2. **Modular SQL Modeling (`weather_dbt/models/`):** Transforms raw Parquet records into `dim_locations`, `fact_weather_hourly`, and a materialized `mart_daily_weather` table inside DuckDB.
3. **Automated Data Quality & CI/CD (`.github/workflows/daily_elt.yml`):** Enforces `unique` and `not_null` tests via `dbt build` and runs daily at 00:00 UTC (8:00 AM PHT).
4. **Interactive BI Dashboard (`dashboard.py`):** Queries `mart_daily_weather` from DuckDB to render interactive Plotly temperature trends, KPI cards, and city filters in Streamlit.

## How to Run
```bash
pip install requests pandas pyarrow dbt-duckdb streamlit plotly
python load_duckdb.py
cd weather_dbt && dbt build --profiles-dir . && cd ..
streamlit run dashboard.py
```
