from flask import Flask
from flask_swagger_ui import get_swaggerui_blueprint
import os
from dotenv import load_dotenv

from service.weather_service import WeatherService
from providers.openweather import OpenWeatherProvider
from providers.google_weather import GoogleWeatherProvider
from api.weather import WeatherHandler


load_dotenv()

app = Flask(__name__)

def bootstrap():
    mode = os.getenv("WEATHER_MODE", "openweather").lower()
    if mode == "openweather":
        openweather_key = os.getenv("OPENWEATHER_API_KEY")
        provider = OpenWeatherProvider(api_key=openweather_key)
    elif mode == "google":
        google_key = os.getenv("GOOGLE_WEATHER_API_KEY")
        provider = GoogleWeatherProvider(api_key=google_key)
    
    service = WeatherService(provider=provider)
    return WeatherHandler(service)

weather_handler = bootstrap()

# Swagger UI configuration
SWAGGER_URL = '/swagger'
API_URL = '/swagger.json'
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={
        'app_name': "Weather Example API"
    }
)
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

@app.route('/api/v1/weather', methods=['GET', 'POST']) # Добавили POST
def get_weather():
    return weather_handler.handle_get_weather()

@app.route('/swagger.json')
def swagger():
    # Сюда стоит добавить описание новых параметров: 
    # 'city' в query и 'locations' в body для POST
    return {
        "swagger": "2.0",
        "info": {
            "title": "Weather Professional API",
            "version": "1.1",
            "description": "API с поддержкой нескольких провайдеров и поиском по городам"
        },
        "basePath": "/api/v1",
        "paths": {
            "/weather": {
                "get": {
                    "summary": "Get Weather (City or Coords)",
                    "tags": ["weather"],
                    "parameters": [
                        {"name": "city", "in": "query", "type": "string", "description": "Name of the city (Minsk, Tokyo, etc.)"},
                        {"name": "lat", "in": "query", "type": "string", "description": "Latitude"},
                        {"name": "lon", "in": "query", "type": "string", "description": "Longitude"}
                    ],
                    "responses": {"200": {"description": "Success"}}
                },
                "post": {
                    "summary": "Get Multiple Locations",
                    "tags": ["weather"],
                    "parameters": [
                        {
                            "name": "body",
                            "in": "body",
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "locations": {
                                        "type": "array",
                                        "items": {"type": "string", "example": "Minsk"}
                                    }
                                }
                            }
                        }
                    ],
                    "responses": {"200": {"description": "Success"}}
                }
            }
        }
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)