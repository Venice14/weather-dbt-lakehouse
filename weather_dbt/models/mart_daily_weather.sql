SELECT
    l.city_name,
    f.forecast_date,
    ROUND(MIN(f.temperature_c), 1) AS min_temp_c,
    ROUND(MAX(f.temperature_c), 1) AS max_temp_c,
    ROUND(AVG(f.temperature_c), 1) AS avg_temp_c,
    ROUND(MAX(f.wind_speed_kmh), 1) AS max_wind_kmh
FROM {{ ref('fact_weather_hourly') }} f
JOIN {{ ref('dim_locations') }} l
    ON f.location_id = l.location_id
GROUP BY l.city_name, f.forecast_date
ORDER BY f.forecast_date ASC, l.city_name ASC
