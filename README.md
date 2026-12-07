# Modern Data Stack: Weather Lakehouse with Python, Parquet, DuckDB & dbt

An end-to-end analytics engineering project demonstrating the modern ELT (Extract, Load, Transform) pattern. Python extracts live weather forecasts into a Parquet data lake, and dbt transforms the raw data into a tested Star Schema inside DuckDB.

## Architecture
1. **Extract & Load (load_duckdb.py):** Pulls live 7-day hourly weather forecasts for Guinobatan, Legazpi, and Manila from the Open-Meteo REST API and writes columnar Parquet files (
aw_weather_hourly.parquet).
2. **Modular SQL Transformations (weather_dbt/models/):**
   - dim_locations.sql: Dimension table of distinct Philippine cities and coordinates.
   - act_weather_hourly.sql: Hourly weather fact table read directly from Parquet.
   - mart_daily_weather.sql: Materialized analytics table aggregating daily min, max, and average temperatures per city.
3. **Automated Data Quality (weather_dbt/models/schema.yml):** Enforces unique and 
ot_null tests across keys and metrics via dbt build.

## How to Run
`ash
pip install requests pandas pyarrow
python load_duckdb.py
cd weather_dbt
dbt build --profiles-dir .
dbt show --select mart_daily_weather --profiles-dir .
`
