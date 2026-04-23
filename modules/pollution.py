import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_handler import read_json, append_json_list, write_json
from utils.api_handler import get_weather_data

def render():
    st.title("☁️ Pollution Monitoring")
    st.markdown("Fetch real-time pollution data via OpenWeather API.")
    
    settings = read_json("settings.json") or {}
    api_key = settings.get("api_key", "")
    
    with st.expander("API Settings (Optional)"):
        new_key = st.text_input("OpenWeather API Key", value=api_key, type="password")
        if st.button("Save API Key"):
            settings["api_key"] = new_key
            write_json("settings.json", settings)
            st.success("API Key Saved!")

    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.subheader("Fetch Live Data")
        area = st.selectbox("Select Area for Data Fetch", ["Downtown", "Uptown", "Suburbs", "Industrial", "Airport Road"])
        city = st.text_input("Map Area to City", value="London")
        
        if st.button("Fetch Pollution Data"):
            with st.spinner("Fetching data from DB API..."):
                current_key = read_json("settings.json").get("api_key", "")
                p_data = get_weather_data(city, current_key)
                
                if p_data:
                    p_data["area"] = area
                    append_json_list("pollution.json", p_data)
                    st.success("Pollution data fetched & saved!")
                    
                    st.metric("New AQI", p_data["aqi"])
                    st.metric("PM 2.5", f"{p_data['pm25']:.1f}")
                else:
                    st.error("Failed to fetch data.")
                    
    with col2:
        st.subheader("Pollution Trends")
        data = read_json("pollution.json")
        if data:
            df = pd.DataFrame(data)
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            fig = px.line(df, x='timestamp', y='aqi', color='area', title="AQI Over Time by Area")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No pollution data found.")
