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