import requests
from .base import WeatherProvider

class GoogleWeatherProvider(WeatherProvider):
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://weather.googleapis.com/v1/currentConditions:lookup"
        self.forecast_url = "https://weather.googleapis.com/v1/forecast:lookup"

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

    def get_forecast(self, lat: float, lon: float) -> list:
        params = {
            "location.latitude": lat,
            "location.longitude": lon,
            "key": self.api_key
        }
        response = requests.get(self.forecast_url, params=params)
        if response.status_code != 200:
            raise Exception(f"Google Weather API error: {response.status_code}")

        data = response.json()
        return [
            {
                "datetime": f"{day['displayDate']['year']}-{day['displayDate']['month']:02d}-{day['displayDate']['day']:02d}",
                "temp": day["maxTemperature"]["degrees"],
                "description": day["daytimeForecast"]["weatherCondition"]["description"]["text"]
            }
            for day in data["forecastDays"]
        ]
