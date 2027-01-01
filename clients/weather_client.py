import requests
import json
from pathlib import Path

with open(Path(__file__).resolve().parent.parent / "egypt_cities.json", "r", encoding="utf-8") as f:
    CITIES = json.load(f)

class WeatherClient():
    def __init__(self):
        self.base_url = "https://api.open-meteo.com/v1/forecast"

    def get_weather(self, city: str) -> dict | None:
        city_lower = city.lower()

        if city_lower not in CITIES:
            print(f"Unknown City: {city}")
            print(f"Available Cities: {", ".join(CITIES.keys())}")
            return None
        
        coords = CITIES[city_lower]

        try:
            response = requests.get(
                self.base_url,
                params={
                    "latitude": coords["lat"],
                    "longitude": coords["lon"],
                    "current": "temperature_2m",
                }
            )

        except requests.RequestException as e :
            print(f"Network Error: {e}")
            return None
        
        if response.status_code != 200:
            print(f"Failed {response.status_code}")
            return None
        
        data = response.json()

        return {
            "City Name": city.title(),
            "Temperature": f"{data["current"]["temperature_2m"]} C"
        }
    