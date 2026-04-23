import streamlit as st
import pandas as pd
import plotly.express as px
import pydeck as pdk
from utils.data_handler import read_json

def render():
    st.title("🌍 City Overview & Analytics")
    st.markdown("Detailed breakdown of traffic and pollution by area.")
    
    traffic_data = read_json("traffic.json")
    pollution_data = read_json("pollution.json")
    
    if not traffic_data or not pollution_data:
        st.info("Not enough data. Please generate sample data or input new data.")
        return
        
    df_t = pd.DataFrame(traffic_data)
    df_p = pd.DataFrame(pollution_data)
    
    # Area wise aggregation
    st.subheader("Area Wise Summary")
    df_t['total_vehicles'] = df_t['cars'] + df_t['bikes'] + df_t['buses'] + df_t['trucks']
    area_summary = df_t.groupby('area').agg({'total_vehicles':'mean', 'congestion_level':'mean'}).reset_index()
    
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.bar(area_summary, x='area', y='congestion_level', color='congestion_level',
                      title="Average Congestion by Area", color_continuous_scale="Reds")
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        df_p_agg = df_p.groupby('area').agg({'aqi':'mean'}).reset_index()
        fig2 = px.bar(df_p_agg, x='area', y='aqi', color='aqi',
                      title="Pollution Hotspots (AQI)", color_continuous_scale="YlOrBr")
        st.plotly_chart(fig2, use_container_width=True)
        
    st.divider()
    
    st.subheader("Route Suggestions")
    min_congestion_idx = area_summary['congestion_level'].idxmin()
    best_area = area_summary.loc[min_congestion_idx, 'area']
    st.success(f"✅ **Best Route/Area for Low Traffic & Low Congestion:** {best_area}")
    
    st.subheader("Peak Traffic Times Analysis")
    df_t['timestamp'] = pd.to_datetime(df_t['timestamp'])
    df_t['hour'] = df_t['timestamp'].dt.hour
    hourly_traffic = df_t.groupby('hour')['total_vehicles'].mean().reset_index()
    
    fig3 = px.line(hourly_traffic, x='hour', y='total_vehicles', markers=True, title="Average Vehicle Count by Hour of Day", color_discrete_sequence=['#4CAF50'])
    st.plotly_chart(fig3, use_container_width=True)
