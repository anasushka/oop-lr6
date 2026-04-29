import os
from flask import Flask
from flask_swagger_ui import get_swaggerui_blueprint
from dotenv import load_dotenv

from controllers.weather import WeatherService
from api.weather import WeatherHandler
from clients.factory import get_provider

load_dotenv()
app = Flask(__name__)

def bootstrap():
    provider = get_provider()
    service = WeatherService(provider=provider)
    return WeatherHandler(service)

weather_handler = bootstrap()

SWAGGER_URL = '/swagger'
API_URL = '/swagger.json'
swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={'app_name': "Weather Example API"}
)
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

@app.route('/api/v1/weather', methods=['GET'])
def get_weather():
    return weather_handler.handle_get_weather()

@app.route('/api/v1/weather/locations', methods=['POST'])
def get_weather_multi():
    return weather_handler.handle_get_weather()

@app.route('/api/v1/weather/coordinates', methods=['GET'])
def get_weather_by_coords():
    return weather_handler.handle_get_weather()

@app.route('/api/v1/forecast', methods=['GET'])
def get_forecast_by_city():
    return weather_handler.handle_get_forecast()

@app.route('/api/v1/forecast/coordinates', methods=['GET'])
def get_forecast_by_coords():
    return weather_handler.handle_get_forecast()

@app.route('/swagger.json')
def swagger():
    return {
        "swagger": "2.0",
        "info": {
            "title": "Weather Professional API",
            "version": "1.1",
            "description": "API с поддержкой динамического выбора провайдеров и поиска по городам"
        },
        "basePath": "/api/v1",
        "paths": {
            "/weather": {
                "get": {
                    "summary": "Get Weather by City",
                    "tags": ["weather"],
                    "parameters": [
                        {
                            "name": "provider",
                            "in": "query",
                            "type": "string",
                            "enum": ["openweather", "google"],
                            "description": "Choice of provider (optional)"
                        },
                        {
                            "name": "city",
                            "in": "query",
                            "type": "string",
                            "required": True,
                            "description": "City name (Minsk, London, Tokyo, Shanghai, Warsaw)"
                        }
                    ],
                    "responses": {
                        "200": {"description": "Successful request"},
                        "400": {"description": "Invalid parameters"},
                        "500": {"description": "Server error"}
                    }
                }
            },
            "/weather/coordinates": {
                "get": {
                    "summary": "Get Weather by Coordinates",
                    "tags": ["weather"],
                    "parameters": [
                        {
                            "name": "provider",
                            "in": "query",
                            "type": "string",
                            "enum": ["openweather", "google"],
                            "description": "Choice of provider (optional)"
                        },
                        {
                            "name": "lat",
                            "in": "query",
                            "type": "number",
                            "required": True,
                            "description": "Latitude"
                        },
                        {
                            "name": "lon",
                            "in": "query",
                            "type": "number",
                            "required": True,
                            "description": "Longitude"
                        }
                    ],
                    "responses": {
                        "200": {"description": "Successful request"},
                        "400": {"description": "Invalid parameters"},
                        "500": {"description": "Server error"}
                    }
                }
            },
            "/forecast": {
                "get": {
                    "summary": "Get Forecast by City",
                    "tags": ["forecast"],
                    "parameters": [
                        {
                            "name": "provider",
                            "in": "query",
                            "type": "string",
                            "enum": ["openweather", "google"],
                            "description": "Choice of provider (optional)"
                        },
                        {
                            "name": "city",
                            "in": "query",
                            "type": "string",
                            "required": True,
                            "description": "City name (Minsk, London, Tokyo, Shanghai, Warsaw)"
                        }
                    ],
                    "responses": {
                        "200": {"description": "Successful request"},
                        "400": {"description": "Invalid parameters"},
                        "500": {"description": "Server error"}
                    }
                }
            },
            "/forecast/coordinates": {
                "get": {
                    "summary": "Get Forecast by Coordinates",
                    "tags": ["forecast"],
                    "parameters": [
                        {
                            "name": "provider",
                            "in": "query",
                            "type": "string",
                            "enum": ["openweather", "google"],
                            "description": "Choice of provider (optional)"
                        },
                        {
                            "name": "lat",
                            "in": "query",
                            "type": "number",
                            "required": True,
                            "description": "Latitude"
                        },
                        {
                            "name": "lon",
                            "in": "query",
                            "type": "number",
                            "required": True,
                            "description": "Longitude"
                        }
                    ],
                    "responses": {
                        "200": {"description": "Successful request"},
                        "400": {"description": "Invalid parameters"},
                        "500": {"description": "Server error"}
                    }
                }
            },
            "/weather/locations": {
                "post": {
                    "summary": "Get Weather for Multiple Locations",
                    "tags": ["weather"],
                    "parameters": [
                        {
                            "name": "provider",
                            "in": "query",
                            "type": "string",
                            "enum": ["openweather", "google"],
                            "description": "Choice of provider (optional)"
                        },
                        {
                            "name": "body",
                            "in": "body",
                            "schema": {
                                "type": "object",
                                "properties": {
                                    "locations": {
                                        "type": "array",
                                        "items": {
                                            "oneOf": [
                                                {"type": "string", "example": "Minsk"},
                                                {
                                                    "type": "object",
                                                    "properties": {
                                                        "lat": {"type": "number"},
                                                        "lon": {"type": "number"}
                                                    }
                                                }
                                            ]
                                        }
                                    }
                                }
                            }
                        }
                    ],
                    "responses": {
                        "200": {"description": "Successful request"}
                    }
                }
            }
        }
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)
