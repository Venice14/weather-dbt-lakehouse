import requests
import pandas as pd
from datetime import datetime, timezone

CITIES = [
    {"location_id": 1, "city_name": "Guinobatan", "region": "Albay", "lat": 13.19, "lon": 123.60},
    {"location_id": 2, "city_name": "Legazpi", "region": "Albay", "lat": 13.14, "lon": 123.73},
    {"location_id": 3, "city_name": "Manila", "region": "NCR", "lat": 14.60, "lon": 120.98},
]

url = "".join(["https:", "//", "api.", "open-meteo", ".com", "/v1/forecast"])
all_frames = []

print("1. Extracting live weather for 3 cities...")
for city in CITIES:
    params = {
        "latitude": city["lat"],
        "longitude": city["lon"],
        "hourly": "temperature_2m,wind_speed_10m"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    hourly = response.json()["hourly"]

    df_city = pd.DataFrame({
        "location_id": city["location_id"],
        "city_name": city["city_name"],
        "region": city["region"],
        "latitude": city["lat"],
        "longitude": city["lon"],
        "forecast_time": hourly["time"],
        "temperature_c": hourly["temperature_2m"],
        "wind_speed_kmh": hourly["wind_speed_10m"]
    })
    all_frames.append(df_city)

df = pd.concat(all_frames, ignore_index=True)
df = df.dropna(subset=["temperature_c"])
df["extracted_at_utc"] = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")

df.to_parquet("raw_weather_hourly.parquet", index=False)
print(f"SUCCESS! Saved {len(df)} rows to raw_weather_hourly.parquet")
