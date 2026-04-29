import requests
from .base import WeatherProvider

class GoogleWeatherProvider(WeatherProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.google.com/weather"

    def get_weather(self, lat: float, lon: float) -> dict:
        params = {
            "lat": lat,
            "lon": lon,
            "key": self.api_key
        }
        response = requests.get(self.base_url, params=params)
        if response.status_code != 200:
            raise Exception(f"Google Weather API error: {response.status_code}")
        
        data = response.json()
        return {
            "temp": data["data"]["temp_c"],
            "description": data["data"]["conditiontext"],
            "provider": "GoogleWeatherProvider"
        }