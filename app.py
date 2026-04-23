import streamlit as st
import os

st.set_page_config(
    page_title="EcoFlow AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize application data
from utils.data_handler import init_db
from utils.seeder import generate_sample_data

init_db()
generate_sample_data()

# Styling
st.markdown("""
<style>
    [data-testid="stSidebar"] {
        background-color: #1a1a2e;
    }
    .stApp {
        background-color: #0f0f1a;
    }
    h1, h2, h3, h4, span, p {
        color: #e6e6e6 !important;
    }
    [data-testid="stMetricValue"] {
        color: #4CAF50 !important;
        font-weight: 800;
    }
    div[data-testid="stMetric"] {
        background-color: #1e1e35;
        border-radius: 10px;
        padding: 15px;
        border: 1px solid #33334d;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
</style>
""", unsafe_allow_html=True)

# Import Pages
from modules import dashboard, overview, traffic, pollution, predictions, pipeline, dataset

# Sidebar Navigation Mode
st.sidebar.title("🌍 EcoFlow AI")
st.sidebar.markdown("*Smart Traffic & Pollution System*")

menu = [
    "1. Dashboard",
    "2. Overview",
    "3. Traffic Monitoring",
    "4. Pollution Monitoring",
    "5. Predictions",
    "6. Pipeline Page",
    "7. Dataset Upload"
]

selection = st.sidebar.radio("Navigation", menu)

st.sidebar.divider()
st.sidebar.info("Developed for Advanced Traffic & Pollution Management.")

# Routing
if selection == "1. Dashboard":
    dashboard.render()
elif selection == "2. Overview":
    overview.render()
elif selection == "3. Traffic Monitoring":
    traffic.render()
elif selection == "4. Pollution Monitoring":
    pollution.render()
elif selection == "5. Predictions":
    predictions.render()
elif selection == "6. Pipeline Page":
    pipeline.render()
elif selection == "7. Dataset Upload":
    dataset.render()
