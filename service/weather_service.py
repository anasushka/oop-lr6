from providers.base import WeatherProvider

class WeatherService:

    CITIES = {
        "Shanghai": (31.2, 121.4),
        "New York": (40.7128, -74.0060),
        "London": (51.5074, -0.1278),
        "Tokyo": (35.6895, 139.6917),
        "Minsk": (53.9, 27.5)
    }

    def __init__(self, provider: WeatherProvider):
        self.provider = provider

    def get_current_weather(self, lat: float, lon: float) -> dict:
        # Вызываем именно тот метод, который есть у провайдера!
        return self.provider.get_weather(lat, lon)

    def get_weather_by_city(self, city_name: str) -> dict:
        if city_name not in self.CITIES:
            raise ValueError(f"City '{city_name}' is not supported")

        lat, lon = self.CITIES[city_name]
        return self.provider.get_weather(lat, lon)