# EcoFlow AI

EcoFlow AI is a Streamlit app for monitoring traffic and air pollution, visualizing trends, and generating basic predictions using locally stored data.

## Features

- Dashboard and overview pages
- Traffic monitoring (area-wise congestion and volume)
- Pollution monitoring (AQI and pollutant breakdown) with optional OpenWeather data
- Predictions page (scikit-learn based)
- Pipeline page and dataset upload

## Tech Stack

- Python + Streamlit
- Pandas, Plotly, Altair, Folium, PyDeck
- Scikit-learn

## Getting Started

1. Create and activate a virtual environment

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app

```bash
streamlit run app.py
```

The app initializes and uses JSON files under the `data/` folder for storage.

## OpenWeather API Key

If you want live weather/air-pollution data, set your OpenWeather API key in the app (Pollution page). The key is stored in `data/settings.json`.

## Project Structure

- `app.py` — Streamlit entrypoint and navigation
- `modules/` — Streamlit pages
- `utils/` — data access, API integration, ML utilities, sample data seeding
- `data/` — JSON storage used by the app
