import streamlit as st

def generate_sample_data():
    from utils.data_handler import read_json, write_json
    import random
    from datetime import datetime, timedelta
    
    t_data = read_json("traffic.json")
    if not t_data:
        areas = ["Downtown", "Uptown", "Suburbs", "Industrial", "Airport Road"]
        sample_traffic = []
        sample_pollution = []
        
        now = datetime.now()
        for i in range(20):
            past_time = now - timedelta(hours=i*2)
            area = random.choice(areas)
            
            # Traffic
            sample_traffic.append({
                "timestamp": past_time.isoformat(),
                "area": area,
                "cars": random.randint(50, 300),
                "bikes": random.randint(20, 150),
                "buses": random.randint(5, 30),
                "trucks": random.randint(0, 40),
                "congestion_level": random.randint(20, 95)
            })
            
            # Pollution
            sample_pollution.append({
                "timestamp": past_time.isoformat(),
                "area": area,
                "aqi": random.randint(40, 250),
                "pm25": random.uniform(10, 100),
                "pm10": random.uniform(20, 150),
                "co": random.uniform(0.5, 3.0),
                "temp": random.uniform(22, 38),
                "humidity": random.uniform(40, 85)
            })
            
        write_json("traffic.json", sample_traffic)
        write_json("pollution.json", sample_pollution)
        
    a_data = read_json("alerts.json")
    if not a_data:
        write_json("alerts.json", [
            {"timestamp": datetime.now().isoformat(), "type": "Traffic", "message": "Heavy Congestion on Airport Road", "severity": "High"},
            {"timestamp": datetime.now().isoformat(), "type": "Environment", "message": "High PM2.5 levels Downtown", "severity": "Medium"}
        ])
