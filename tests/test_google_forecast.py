import pytest
from unittest.mock import MagicMock, patch
from clients.google_weather import GoogleWeatherProvider

def test_google_forecast_normal():
    provider = GoogleWeatherProvider(api_key="test_api_key")

    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "forecastDays": [
            {
                "displayDate": {"year": 2026, "month": 4, "day": 29},
                "maxTemperature": {"degrees": 22.0},
                "daytimeForecast": {
                    "weatherCondition": {"description": {"text": "Sunny"}}
                }
            },
            {
                "displayDate": {"year": 2026, "month": 4, "day": 30},
                "maxTemperature": {"degrees": 18.5},
                "daytimeForecast": {
                    "weatherCondition": {"description": {"text": "Cloudy"}}
                }
            }
        ]
    }

    with patch('requests.get', return_value=mock_response):
        forecast = provider.get_forecast(53.9, 27.5)

    assert len(forecast) == 2
    assert forecast[0]["datetime"] == "2026-04-29"
    assert forecast[0]["temp"] == 22.0
    assert forecast[0]["description"] == "Sunny"
    assert forecast[1]["datetime"] == "2026-04-30"

def test_google_forecast_api_error():
    provider = GoogleWeatherProvider(api_key="test_api_key")

    mock_response = MagicMock()
    mock_response.status_code = 403

    with patch('requests.get', return_value=mock_response):
        with pytest.raises(Exception, match="Google Weather API error: 403"):
            provider.get_forecast(53.9, 27.5)
