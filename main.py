import streamlit as st
from dotenv import load_dotenv
import os
from src.api_client import WeatherAPI
from src.alert_engine import AlertEngine
from src.utils import save_to_report

# Load API Key
load_dotenv()

# Initialize Components
api = WeatherAPI()
engine = AlertEngine()

st.set_page_config(page_title="Weather Alert Pro", layout="wide")

st.title("🌦️ Weather Forecast & Alert Application")
st.markdown("---")

# Sidebar for Controls
st.sidebar.header("Configuration")
city = st.sidebar.text_input("Target City", "New York")
mode = st.sidebar.selectbox("Operation Mode", ["Real-Time API", "Virtual Simulation"])

# Logic for Analysis
if st.button("Run System Analysis"):
    with st.spinner('Fetching Meteorological Data...'):
        
        if mode == "Virtual Simulation":
            # Hardcoded data to test the alert engine
            data = {
                "name": "Simulated City",
                "main": {"temp": 42.5, "humidity": 85},
                "weather": [{"main": "Thunderstorm", "description": "severe storms"}]
            }
        else:
            data = api.fetch_weather(city)

        if "error" in data:
            st.error(f"API Error: {data['error']}. Check your API Key in .env file.")
        else:
            # Layout
            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader(f"Current Stats: {data['name']}")
                st.metric("Temperature", f"{data['main']['temp']}°C")
                st.metric("Humidity", f"{data['main']['humidity']}%")
                st.write(f"**Condition:** {data['weather'][0]['description'].capitalize()}")

            with col2:
                st.subheader("System Alerts")
                active_alerts = engine.evaluate(data)
                
                if active_alerts:
                    for alert in active_alerts:
                        st.error(alert)
                else:
                    st.success("✅ Environmental parameters within safe limits.")

            # Save & Export
            report_path = save_to_report(data, active_alerts)
            st.info(f"💾 Report logged successfully in `{report_path}`")