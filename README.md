# 🌦️ Weather Forecast & Alert Application

## 📌 Project Overview
This is an **Industry-Oriented Weather Monitoring System** built with Python. It automates the process of fetching real-time meteorological data, analyzing environmental conditions against safety thresholds, and triggering instant alerts. This project demonstrates proficiency in API integration, modular software design, and automated data logging.

## 🚀 Key Features
*   **Real-Time API Integration:** Fetches live data from OpenWeatherMap.
*   **Custom Alert Engine:** Monitors parameters like high temperature (>35°C), extreme humidity (>80%), and precipitation.
*   **Virtual Simulation Mode:** Allows testing of alert logic without real-time extreme weather.
*   **Interactive UI:** Built with Streamlit for a professional dashboard experience.
*   **Automated Reporting:** Logs weather events and alerts into CSV files for historical audit.

## 📂 Project Structure
```text
Weather-Alert-App/
├── data/               # Historical logs
├── reports/            # Generated CSV reports
├── src/                # Core Logic
│   ├── api_client.py   # API Handshake
│   ├── alert_engine.py # Threshold Logic
│   └── utils.py        # Logging Helpers
├── main.py             # Dashboard Entry Point
├── .env                # Private API Keys (Excluded)
└── requirements.txt    # Project Dependencies