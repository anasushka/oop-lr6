import pytest
from unittest.mock import MagicMock, patch
from clients.openweather import OpenWeatherProvider

def test_openweather_forecast_normal():
    provider = OpenWeatherProvider(api_key="test_api_key")

    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.raise_for_status = MagicMock()
    mock_response.json.return_value = {
        "list": [
            {
                "dt_txt": "2026-04-29 12:00:00",
                "main": {"temp": 18.0},
                "weather": [{"description": "clear sky"}]
            },
            {
                "dt_txt": "2026-04-29 15:00:00",
                "main": {"temp": 20.5},
                "weather": [{"description": "few clouds"}]
            }
        ]
    }

    with patch('requests.get', return_value=mock_response):
        forecast = provider.get_forecast(53.9, 27.5)

    assert len(forecast) == 2
    assert forecast[0]["datetime"] == "2026-04-29 12:00:00"
    assert forecast[0]["temp"] == 18.0
    assert forecast[0]["description"] == "clear sky"

def test_openweather_forecast_api_error():
    provider = OpenWeatherProvider(api_key="test_api_key")

    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = Exception("500 Server Error")

    with patch('requests.get', return_value=mock_response):
        with pytest.raises(Exception):
            provider.get_forecast(53.9, 27.5)
