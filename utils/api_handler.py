import requests

def get_weather_data(city, api_key=None):
    # If no API key is provided, return mocked data for demonstration
    if not api_key or api_key.strip() == "":
        import random
        return {
            "aqi": random.randint(30, 200),
            "pm25": random.uniform(10.0, 75.0),
            "pm10": random.uniform(20.0, 150.0),
            "co": random.uniform(0.1, 2.0),
            "temp": random.uniform(20.0, 35.0),
            "humidity": random.uniform(30.0, 90.0)
        }
        
    # OpenWeather Geocoding API to get lat/lon
    # Then Air Pollution API
    # Since OpenWeather air pollution API requires lat/lon, we first fetch weather to get coords
    weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    try:
        w_res = requests.get(weather_url)
        w_res.raise_for_status()
        w_data = w_res.json()
        
        lat = w_data["coord"]["lat"]
        lon = w_data["coord"]["lon"]
        
        # Now fetch pollution data
        pol_url = f"http://api.openweathermap.org/data/2.5/air_pollution?lat={lat}&lon={lon}&appid={api_key}"
        p_res = requests.get(pol_url)
        p_res.raise_for_status()
        p_data = p_res.json()
        
        pollutant = p_data["list"][0]["components"]
        aqi_level = p_data["list"][0]["main"]["aqi"]
        
        # AQI mapping approx fallback (OpenWeather AQI is 1-5, we scale it to somewhat realistic Indian/US AQI scale just for visual)
        aqi_scaled = aqi_level * 50 + random.randint(10, 30)

        return {
            "aqi": aqi_scaled,
            "pm25": pollutant.get("pm2_5", 0),
            "pm10": pollutant.get("pm10", 0),
            "co": pollutant.get("co", 0),
            "temp": w_data["main"]["temp"],
            "humidity": w_data["main"]["humidity"]
        }
    except Exception as e:
        print(f"API Error: {e}")
        return None
