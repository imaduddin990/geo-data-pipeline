import json
import requests
from datetime import datetime

url = "https://api.open-meteo.com/v1/forecast?latitude=3.0738&longitude=101.5183&current=temperature_2m"

response = requests.get(url)

data = response.json()

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

filename = f"data/raw/weather_raw_{timestamp}.json"

with open(filename, "w") as file:
    json.dump(data, file, indent=4)

print(f"Raw API response saved to {filename}")
