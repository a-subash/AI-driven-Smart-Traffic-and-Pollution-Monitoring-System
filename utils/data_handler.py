import json
import os
from datetime import datetime

DATA_DIR = "data"

def init_db():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    
    defaults = {
        "traffic.json": [],
        "pollution.json": [],
        "predictions.json": {},
        "alerts.json": [],
        "datasets.json": [],
        "settings.json": {"api_key": ""}
    }
    
    for filename, default_data in defaults.items():
        filepath = os.path.join(DATA_DIR, filename)
        if not os.path.exists(filepath):
            with open(filepath, 'w') as f:
                json.dump(default_data, f, indent=4)

def read_json(filename):
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return None
    with open(filepath, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return None

def write_json(filename, data):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=4)

def append_json_list(filename, new_item):
    data = read_json(filename)
    if data is None:
        data = []
    
    if "timestamp" not in new_item:
        new_item["timestamp"] = datetime.now().isoformat()
        
    data.append(new_item)
    write_json(filename, data)
