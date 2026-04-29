import os
from providers.openweather import OpenWeatherProvider
from providers.google_weather import GoogleWeatherProvider

def get_provider(name: str = None):
    if not name:
        name = os.getenv("WEATHER_MODE", "openweather")
    
    name = name.lower()
    
    if name == "google":
        return GoogleWeatherProvider(api_key=os.getenv("GOOGLE_WEATHER_API_KEY"))
    
    return OpenWeatherProvider(api_key=os.getenv("OPENWEATHER_API_KEY"))