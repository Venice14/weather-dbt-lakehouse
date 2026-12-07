SELECT DISTINCT
    location_id,
    city_name,
    region,
    latitude,
    longitude
FROM read_parquet('../raw_weather_hourly.parquet')
