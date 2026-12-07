{% snapshot weather_forecast_history %}

{{
    config(
      target_schema='main',
      unique_key="location_id || '-' || forecast_time",
      strategy='check',
      check_cols=['temperature_c', 'wind_speed_kmh']
    )
}}

SELECT
    location_id,
    city_name,
    forecast_time,
    temperature_c,
    wind_speed_kmh,
    extracted_at_utc
FROM read_parquet('../raw_weather_hourly.parquet')

{% endsnapshot %}
