import pytest
from unittest.mock import MagicMock, patch
from providers.google_weather import GoogleWeatherProvider

def test_google_weather_data_normal():
    provider = GoogleWeatherProvider(api_key="test_api_key")

    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "temperature": {"degrees": 25},
        "weatherCondition": {"description": {"text": "Sunny"}}
    }

    with patch('requests.get', return_value=mock_response):
        weather = provider.get_weather(40.7128, -74.0060)

    assert weather["temp"] == 25
    assert weather["description"] == "Sunny"
    assert weather["provider"] == "GoogleWeatherProvider"

def test_google_weather_api_error():
    provider = GoogleWeatherProvider(api_key="test_api_key")

    mock_response = MagicMock()
    mock_response.status_code = 403

    with patch('requests.get', return_value=mock_response):
        with pytest.raises(Exception, match="Google Weather API error: 403"):
            provider.get_weather(40.7128, -74.0060)