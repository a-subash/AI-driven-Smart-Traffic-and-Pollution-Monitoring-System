import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

def predict_traffic(historical_counts):
    """
    Given a list of historical total vehicle counts, predict the next value.
    If not enough data, return a dummy prediction.
    """
    if not historical_counts or len(historical_counts) < 3:
        return np.random.randint(100, 500)
    
    X = np.arange(len(historical_counts)).reshape(-1, 1)
    y = np.array(historical_counts)
    
    model = LinearRegression()
    model.fit(X, y)
    
    next_index = np.array([[len(historical_counts)]])
    pred = model.predict(next_index)
    
    return max(0, int(pred[0]))

def predict_aqi(historical_aqi):
    """
    Given an array of past AQI values, predict the next one using a Random Forest for variation.
    """
    if not historical_aqi or len(historical_aqi) < 3:
        return np.random.randint(50, 150)
        
    X = np.arange(len(historical_aqi)).reshape(-1, 1)
    y = np.array(historical_aqi)
    
    model = RandomForestRegressor(n_estimators=10, random_state=42)
    model.fit(X, y)
    
    next_index = np.array([[len(historical_aqi)]])
    pred = model.predict(next_index)
    
    return max(0, int(pred[0]))
