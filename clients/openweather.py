import requests
from .base import WeatherProvider

class OpenWeatherProvider(WeatherProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"
        self.forecast_url = "https://api.openweathermap.org/data/2.5/forecast"

    def get_weather(self, lat: float, lon: float) -> dict:
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": "metric"
        }
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        data = response.json()
        return {
            "temp": data["main"]["temp"],
            "description": data["weather"][0]["description"],
            "provider": "OpenWeather"
        }

    def get_forecast(self, lat: float, lon: float) -> list:
        params = {
            "lat": lat,
            "lon": lon,
            "appid": self.api_key,
            "units": "metric"
        }
        response = requests.get(self.forecast_url, params=params)
        response.raise_for_status()
        data = response.json()
        return [
            {
                "datetime": item["dt_txt"],
                "temp": item["main"]["temp"],
                "description": item["weather"][0]["description"]
            }
            for item in data["list"]
        ]
