import streamlit as st
import duckdb
import plotly.express as px

# 1. Page Configuration
st.set_page_config(page_title="Philippine Weather Lakehouse BI", layout="wide")
st.title("🌦️ Philippine Weather Lakehouse Dashboard")
st.markdown("Powered by **Python**, **Parquet**, **DuckDB**, and **dbt**")

# 2. Query the dbt-modeled table from DuckDB
con = duckdb.connect("weather.duckdb", read_only=True)
df_daily = con.execute("SELECT * FROM mart_daily_weather ORDER BY forecast_date, city_name").df()
con.close()

# 3. Interactive Sidebar Filter
cities = df_daily["city_name"].unique().tolist()
selected_cities = st.sidebar.multiselect("Select Cities to Compare", cities, default=cities)

filtered_daily = df_daily[df_daily["city_name"].isin(selected_cities)]

# 4. Top KPI Cards
col1, col2, col3 = st.columns(3)
col1.metric("Hottest Forecast (°C)", f"{filtered_daily['max_temp_c'].max()} °C")
col2.metric("Coolest Forecast (°C)", f"{filtered_daily['min_temp_c'].min()} °C")
col3.metric("Peak Wind Speed (km/h)", f"{filtered_daily['max_wind_kmh'].max()} km/h")

# 5. Interactive Line Chart
st.subheader("7-Day Average Temperature Trend")
fig = px.line(
    filtered_daily,
    x="forecast_date",
    y="avg_temp_c",
    color="city_name",
    markers=True,
    labels={"forecast_date": "Date", "avg_temp_c": "Avg Temp (°C)", "city_name": "City"}
)
st.plotly_chart(fig, use_container_width=True)

# 6. Raw Data Table Preview
st.subheader("Daily Analytics Mart Table (from dbt)")
st.dataframe(filtered_daily, use_container_width=True)
