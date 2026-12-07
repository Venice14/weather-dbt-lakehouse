SELECT
    location_id,
    CAST(forecast_time AS DATE) AS forecast_date,
    forecast_time,
    temperature_c,
    wind_speed_kmh,
    extracted_at_utc
FROM read_parquet('../raw_weather_hourly.parquet')
