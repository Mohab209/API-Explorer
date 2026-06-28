import requests

class JokeClient:
    def __init__(self):
        self.base_url: str = "https://official-joke-api.appspot.com"
    
    def get_random_joke(self) -> dict | None:
        url = f"{self.base_url}/random_joke"

        try:
            response = requests.get(url)
        except requests.RequestException as e :
            print(f"Network Error: {e}")
            return None
        
        if response.status_code != 200:
            print(f"Failed to get joke: {response.status_code}")
            return None
        
        return response.json()