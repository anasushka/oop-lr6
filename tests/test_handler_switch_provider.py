import pytest
from unittest.mock import MagicMock, patch
from flask import Flask
from api.weather import WeatherHandler
from providers.google_weather import GoogleWeatherProvider

def test_handler_switch_provider():
    mock_service = MagicMock()
    handler = WeatherHandler(mock_service)   
    app = Flask(__name__)

    with app.test_request_context('/weather?city=Minsk&provider=google'):
        with patch('api.weather.get_provider') as mock_get_provider:
            mock_google_provider = MagicMock(spec=GoogleWeatherProvider)
            mock_get_provider.return_value = mock_google_provider

            handler.handle_get_weather()

            # Проверки
            mock_get_provider.assert_called_once_with("google")
            assert handler.controller.provider == mock_google_provider