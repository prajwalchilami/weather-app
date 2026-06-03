import streamlit as st
import requests
import pandas as pd

# Page Config
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌦",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

.main {
    background-color: #0f172a;
}

.title {
    text-align: center;
    color: white;
    font-size: 50px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #94a3b8;
    font-size: 18px;
    margin-bottom: 30px;
}

.weather-card {
    background: linear-gradient(135deg,#1e293b,#334155);
    padding: 25px;
    border-radius: 20px;
    text-align: center;
    margin-bottom: 20px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.4);
}

.big-temp {
    font-size: 60px;
    font-weight: bold;
    color: #38bdf8;
}

.city {
    font-size: 30px;
    color: white;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# Heading
st.markdown('<div class="title">🌦 Weather Dashboard</div>',
            unsafe_allow_html=True)

st.markdown('<div class="subtitle">Live Weather using Open-Meteo API</div>',
            unsafe_allow_html=True)

# Input
city = st.text_input("🔍 Enter City Name")

if st.button("Get Weather"):

    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

    geo_data = requests.get(geo_url).json()

    if "results" in geo_data:

        city_name = geo_data["results"][0]["name"]
        country = geo_data["results"][0]["country"]

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]

        weather_url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}"
            f"&current=temperature_2m,"
            f"relative_humidity_2m,"
            f"pressure_msl,"
            f"wind_speed_10m"
            f"&daily=temperature_2m_max,"
            f"temperature_2m_min"
            f"&forecast_days=7"
        )

        data = requests.get(weather_url).json()

        current = data["current"]

        temp = current["temperature_2m"]
        humidity = current["relative_humidity_2m"]
        pressure = current["pressure_msl"]
        wind = current["wind_speed_10m"]

        # Weather Emoji
        if temp > 35:
            icon = "☀️"
            condition = "Hot"
        elif temp > 25:
            icon = "⛅"
            condition = "Pleasant"
        elif temp > 15:
            icon = "☁️"
            condition = "Cloudy"
        else:
            icon = "❄️"
            condition = "Cold"

        # Hero Card
        st.markdown(f"""
        <div class="weather-card">
            <div class="city">{city_name}, {country}</div>
            <div class="big-temp">{temp}°C {icon}</div>
            <h3 style="color:white;">{condition}</h3>
        </div>
        """, unsafe_allow_html=True)

        # Metrics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("🌡 Temperature", f"{temp} °C")

        with col2:
            st.metric("💧 Humidity", f"{humidity}%")

        with col3:
            st.metric("📊 Pressure", f"{pressure} hPa")

        with col4:
            st.metric("🌪 Wind Speed", f"{wind} km/h")

        st.divider()

        # Forecast Table
        st.subheader("📅 7-Day Forecast")

        forecast_df = pd.DataFrame({
            "Date": data["daily"]["time"],
            "Max Temp (°C)": data["daily"]["temperature_2m_max"],
            "Min Temp (°C)": data["daily"]["temperature_2m_min"]
        })

        st.dataframe(
            forecast_df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.error("❌ City Not Found")