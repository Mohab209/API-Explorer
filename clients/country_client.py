import requests
from dotenv import load_dotenv
import os

load_dotenv()

class CountryClient():
    def __init__(self):
        self.base_url: str = "https://api.restcountries.com/countries/v5"
        self.api_key: str = os.getenv("RESTCOUNTRIES_API_KEY")
    
    def get_country(self, name: str) -> dict | None:
        url = f"{self.base_url}/names.common/{name.lower()}"

        try:
            response = requests.get(url, headers={"Authorization": f"Bearer {self.api_key}"})
        except requests.RequestException as e:
            print(f"Network Error: {e}")
            return None
        if response.status_code == 404:
            print(f"Country {name} not found")
            return None
        if response.status_code != 200:
            print(f"Failed: {response.status_code}")
            return None
        
        data = response.json()

        if not data:
            return None
        
        country = data["data"]["objects"][0]

        return {
            "Country Name": country["names"]["common"],
            "Official Name": country["names"]["official"],
            "Capital": country.get("capitals", [{}])[0].get("name", "N/A"),
            "Region": country.get("region", "N/A"),
            "Population": f"{country.get("population", 0)/1000000:.2f} M",
            "Languages": [lang["name"] for lang in country.get("languages", [])],
            "Flag Emoji": country.get("flag", {}).get("emoji", "")
        }