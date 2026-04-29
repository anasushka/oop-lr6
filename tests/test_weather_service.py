from typing import List

import pytest
from service.weather_service import WeatherService
from unittest.mock import MagicMock

def test_service_usue_injected_provider():
    mock_provider = MagicMock()
    mock_provider.get_weather.return_value = {"temp": 25, "provider": "Fake"}
   
    service = WeatherService(provider=mock_provider)

    lat, lon = 40.7128, -74.0060
    result = service.get_current_weather(lat, lon)

    mock_provider.get_weather.assert_called_once_with(lat, lon)
    assert result["temp"] == 25


def test_get_weather_by_city():
    mock_provider = MagicMock()
    mock_provider.get_weather.return_value = {"temp": 30, "provider": "FakeCity"}
    
    service = WeatherService(provider=mock_provider)

    city_name = "Minsk"
    result = service.get_weather_by_city(city_name)

    assert result["temp"] == 30
    mock_provider.get_weather.assert_called_once_with(53.9, 27.5)

def test_get_weather_by_unknown_city():
    mock_provider = MagicMock()
    service = WeatherService(provider=mock_provider)


    with pytest.raises(ValueError):
        service.get_weather_by_city("Moscow")

def test_get_multiple_weather():
    mock_provider = MagicMock()
    mock_provider.get_weather.return_value = {"temp": 20, "provider": "Mock"}
    
    service = WeatherService(provider=mock_provider)

    locations = ["Minsk", {"lat": 51.5074, "lon": -0.1278}]  # Minsk и координаты Лондона

    results = service.get_weather_multi(locations)
    
    assert len(results) == 2
    assert results[0]["city"] == "Minsk"
    assert results[1]["lat"] == 51.5074
    assert mock_provider.get_weather.call_count == 2