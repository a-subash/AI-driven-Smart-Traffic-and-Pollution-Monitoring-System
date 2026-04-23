import streamlit as st

def render():
    st.title("⚙️ Data Pipeline")
    st.markdown("Visual representation of the application's data flow architecture.")
    
    st.subheader("🚦 Traffic Data Flow")
    st.success("""
    **Traffic Input (Manual/Sensors)** ➔ **JSON Storage (traffic.json)** ➔ **Analysis Pandas** ➔ **ML Prediction** ➔ **Dashboard UI**
    """)
    st.info("Traffic inputs are captured from user interface or simulated sensors. Once validated, they are securely appended to the JSON database. Dashboards read this file in near real-time, displaying updated trends and metrics.")

    st.divider()
    
    st.subheader("☁️ Pollution Data Flow")
    st.info("""
    **OpenWeather API Fetch** ➔ **Data Formatting** ➔ **JSON Storage (pollution.json)** ➔ **Forecast Models** ➔ **Dashboard UI**
    """)
    st.success("When initiated, the backend queries the OpenWeather Geocoding and Air Pollution APIs. Resulting metrics (AQI, PM2.5) are formatted and persisted in `pollution.json`. The ML prediction module incorporates these values for future AQI estimates.")
    
    st.divider()
    
    st.subheader("Database File Structure")
    st.code("""
    data/
    ├── traffic.json (Vehicle counts & congestion)
    ├── pollution.json (AQI & Weather data)
    ├── predictions.json (ML model outputs)
    ├── alerts.json (System driven notifications)
    ├── datasets.json (User uploaded files tracking)
    └── settings.json (API configurations)
    """)
