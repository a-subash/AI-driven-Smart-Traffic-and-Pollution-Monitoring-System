import streamlit as st
import pandas as pd
from utils.data_handler import read_json, write_json
from utils.ml_predictor import predict_traffic, predict_aqi

def render():
    st.title("🔮 AI Predictions")
    st.markdown("Machine Learning forecasts for future traffic & pollution levels.")
    
    t_data = read_json("traffic.json")
    p_data = read_json("pollution.json")
    preds = read_json("predictions.json")
    
    if not t_data or not p_data:
        st.warning("Ensure valid historical data exists in Traffic and Pollution modules.")
        return
        
    df_t = pd.DataFrame(t_data)
    df_p = pd.DataFrame(p_data)
    
    df_t['total'] = df_t['cars'] + df_t['bikes'] + df_t['buses'] + df_t['trucks']
    hist_traffic = df_t['total'].tolist()
    hist_aqi = df_p['aqi'].tolist()
    
    if st.button("Run Prediction Models"):
        with st.spinner("Training models and predicting..."):
            pred_t = predict_traffic(hist_traffic)
            pred_a = predict_aqi(hist_aqi)
            
            preds["tomorrow_traffic"] = preds.get("tomorrow_traffic", []) + [pred_t]
            preds["next_aqi"] = preds.get("next_aqi", []) + [pred_a]
            
            write_json("predictions.json", preds)
        st.success("New predictions updated!")
        
    st.divider()
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Traffic Forecast")
        if preds and "tomorrow_traffic" in preds and len(preds["tomorrow_traffic"]) > 0:
            st.metric("Predicted Vehicle Count (Next Day)", preds["tomorrow_traffic"][-1])
            st.line_chart(preds["tomorrow_traffic"])
        else:
            st.info("No traffic predictions available.")
            
    with col2:
        st.subheader("AQI Forecast")
        if preds and "next_aqi" in preds and len(preds["next_aqi"]) > 0:
            st.metric("Predicted AQI (Next Hour)", preds["next_aqi"][-1])
            st.line_chart(preds["next_aqi"])
        else:
            st.info("No AQI predictions available.")
