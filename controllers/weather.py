from clients.base import WeatherProvider
from shared.config_cities import CITIES_CONFIG

class WeatherService:

    def __init__(self, provider: WeatherProvider):
        self.provider = provider
        self.CITIES = CITIES_CONFIG

    def get_current_weather(self, lat: float, lon: float) -> dict:
        return self.provider.get_weather(lat, lon)

    def get_weather_by_city(self, city_name: str) -> dict:
        if city_name not in self.CITIES:
            raise ValueError(f"City '{city_name}' is not supported")

        lat, lon = self.CITIES[city_name]
        return self.provider.get_weather(lat, lon)

    def get_forecast(self, lat: float, lon: float) -> list:
        return self.provider.get_forecast(lat, lon)

    def get_forecast_by_city(self, city_name: str) -> list:
        if city_name not in self.CITIES:
            raise ValueError(f"City '{city_name}' is not supported")

        lat, lon = self.CITIES[city_name]
        return self.provider.get_forecast(lat, lon)

    def get_weather_multi(self, locations: list) -> list:
        results = []
        for loc in locations:
            if isinstance(loc, str):
                if loc not in self.CITIES:
                    raise ValueError(f"City '{loc}' is not supported")
                lat, lon = self.CITIES[loc]
                meta = {"city": loc}
            elif isinstance(loc, dict) and "lat" in loc and "lon" in loc:
                lat, lon = loc["lat"], loc["lon"]
                meta = {"lat": lat, "lon": lon}
            else:
                raise ValueError("Invalid location format. Must be city name or dict with 'lat' and 'lon'.")

            weather = self.provider.get_weather(lat, lon)
            weather.update(meta)
            results.append(weather)

        return results
