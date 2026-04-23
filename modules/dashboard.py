import streamlit as st
import pandas as pd
import plotly.express as px
from utils.data_handler import read_json

def render():
    st.title("📊 EcoFlow AI Dashboard")
    st.markdown("Overview of essential smart city metrics.")
    
    traffic_data = read_json("traffic.json")
    pollution_data = read_json("pollution.json")
    alerts_data = read_json("alerts.json")
    
    df_traffic = pd.DataFrame(traffic_data) if traffic_data else pd.DataFrame()
    df_pollution = pd.DataFrame(pollution_data) if pollution_data else pd.DataFrame()
    
    # Calculate key metrics
    if not df_traffic.empty:
        total_vehicles = df_traffic.iloc[-1]['cars'] + df_traffic.iloc[-1]['bikes'] + df_traffic.iloc[-1]['buses'] + df_traffic.iloc[-1]['trucks']
        avg_congestion = df_traffic['congestion_level'].mean()
    else:
        total_vehicles = 0
        avg_congestion = 0
        
    if not df_pollution.empty:
        latest_aqi = df_pollution.iloc[-1]['aqi']
        latest_temp = df_pollution.iloc[-1]['temp']
        latest_hum = df_pollution.iloc[-1]['humidity']
    else:
        latest_aqi = 0; latest_temp = 0; latest_hum = 0
        
    alerts_count = len(alerts_data) if alerts_data else 0
    
    # Render metric cards
    col1, col2, col3 = st.columns(3)
    col1.metric("🚗 Vehicle Count (Last)", f"{total_vehicles}")
    col2.metric("🚦 Avg Congestion", f"{avg_congestion:.1f}%")
    col3.metric("☁️ Current AQI", f"{latest_aqi:.1f}")
    
    col4, col5, col6 = st.columns(3)
    col4.metric("🌡️ Temperature", f"{latest_temp:.1f} °C")
    col5.metric("💧 Humidity", f"{latest_hum:.1f}%")
    col6.metric("⚠️ Active Alerts", f"{alerts_count}")
    
    st.divider()
    
    # Trend Graphs
    st.subheader("Trends Overview")
    t_col, p_col = st.columns(2)
    
    with t_col:
        if not df_traffic.empty:
            df_traffic['timestamp'] = pd.to_datetime(df_traffic['timestamp'])
            df_traffic = df_traffic.sort_values(by="timestamp")
            
            fig = px.line(df_traffic, x='timestamp', y='congestion_level', title="Traffic Congestion Trend",
                          markers=True, line_shape='spline', color_discrete_sequence=['#ff4b4b'])
            st.plotly_chart(fig, use_container_width=True)
            
    with p_col:
        if not df_pollution.empty:
            df_pollution['timestamp'] = pd.to_datetime(df_pollution['timestamp'])
            df_pollution = df_pollution.sort_values(by="timestamp")
            
            fig2 = px.area(df_pollution, x='timestamp', y='aqi', title="AQI Trend over Time",
                           color_discrete_sequence=['#00b4d8'])
            st.plotly_chart(fig2, use_container_width=True)

    # Alerts summary
    if alerts_data:
        st.subheader("🚨 Recent Alerts")
        for alert in alerts_data[-3:]:
            st.warning(f"**{alert['type']} ({alert['severity']})**: {alert['message']} [{alert['timestamp'][:16]}]")
