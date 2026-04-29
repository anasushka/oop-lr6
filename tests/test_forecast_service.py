import pytest
from unittest.mock import MagicMock
from controllers.weather import WeatherService

MOCK_FORECAST = [
    {"datetime": "2026-04-29 12:00:00", "temp": 18.0, "description": "clear sky"},
    {"datetime": "2026-04-29 15:00:00", "temp": 20.5, "description": "few clouds"},
]

def test_get_forecast_by_coords():
    mock_provider = MagicMock()
    mock_provider.get_forecast.return_value = MOCK_FORECAST

    service = WeatherService(provider=mock_provider)
    result = service.get_forecast(53.9, 27.5)

    mock_provider.get_forecast.assert_called_once_with(53.9, 27.5)
    assert result == MOCK_FORECAST

def test_get_forecast_by_city():
    mock_provider = MagicMock()
    mock_provider.get_forecast.return_value = MOCK_FORECAST

    service = WeatherService(provider=mock_provider)
    result = service.get_forecast_by_city("Minsk")

    mock_provider.get_forecast.assert_called_once_with(53.9, 27.5)
    assert len(result) == 2

def test_get_forecast_unknown_city():
    mock_provider = MagicMock()
    service = WeatherService(provider=mock_provider)

    with pytest.raises(ValueError):
        service.get_forecast_by_city("Moscow")
