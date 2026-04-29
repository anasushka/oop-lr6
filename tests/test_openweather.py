import pytest
from providers.openweather import OpenWeatherProvider       

def test_openweather_initialization():
    key = "fake_api_key"
    provider = OpenWeatherProvider(api_key = key)
    assert provider.api_key == key

def test_openweather_format():
    provider = OpenWeatherProvider(api_key = "test")
    assert hasattr(provider, "get_weather") 