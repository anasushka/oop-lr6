import requests
from .base import WeatherProvider

class GoogleWeatherProvider(WeatherProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://weather.googleapis.com/v1/currentConditions:lookup"

    def get_weather(self, lat: float, lon: float) -> dict:
        params = {
            "location.latitude": lat,
            "location.longitude": lon,
            "key": self.api_key
        }
        response = requests.get(self.base_url, params=params)
        if response.status_code != 200:
            raise Exception(f"Google Weather API error: {response.status_code}")

        data = response.json()
        return {
            "temp": data["temperature"]["degrees"],
            "description": data["weatherCondition"]["description"]["text"],
            "provider": "GoogleWeatherProvider"
        }
