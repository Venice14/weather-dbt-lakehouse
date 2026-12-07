{{
    config(
        materialized='incremental',
        unique_key=['location_id', 'forecast_time']
    )
}}

SELECT
    location_id,
    CAST(forecast_time AS DATE) AS forecast_date,
    forecast_time,
    temperature_c,
    wind_speed_kmh,
    extracted_at_utc
FROM read_parquet('../raw_weather_hourly.parquet')

{% if is_incremental() %}
  -- Only process forecast hours newer than or equal to what is already in the table
  WHERE forecast_time >= (SELECT MAX(forecast_time) FROM {{ this }})
{% endif %}
