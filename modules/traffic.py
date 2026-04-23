import streamlit as st
import pandas as pd
from utils.data_handler import append_json_list, read_json

def render():
    st.title("🚦 Traffic Monitoring")
    st.markdown("Manually input or simulate traffic data entry.")
    
    col1, col2 = st.columns([1, 1.5])
    
    with col1:
        st.subheader("Data Entry Form")
        with st.form("traffic_form"):
            area = st.selectbox("Select Area", ["Downtown", "Uptown", "Suburbs", "Industrial", "Airport Road"])
            cars = st.number_input("Cars Count", min_value=0, value=50)
            bikes = st.number_input("Bikes Count", min_value=0, value=20)
            buses = st.number_input("Buses Count", min_value=0, value=5)
            trucks = st.number_input("Trucks Count", min_value=0, value=2)
            congestion = st.slider("Congestion Level (%)", 0, 100, 30)
            
            submitted = st.form_submit_button("Submit Traffic Data")
            if submitted:
                new_data = {
                    "area": area,
                    "cars": cars,
                    "bikes": bikes,
                    "buses": buses,
                    "trucks": trucks,
                    "congestion_level": congestion
                }
                append_json_list("traffic.json", new_data)
                st.success(f"Data for {area} updated successfully!")
                
    with col2:
        st.subheader("Recent Traffic Log")
        data = read_json("traffic.json")
        if data:
            df = pd.DataFrame(data).sort_values(by="timestamp", ascending=False).head(10)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("No traffic data logged yet.")
