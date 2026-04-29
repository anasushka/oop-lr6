from flask import request, jsonify
from shared.responses.status import StatusResponse
from shared.responses.success import SuccessResponse
from clients.factory import get_provider

class WeatherHandler:
    def __init__(self, weather_service):
        self.controller = weather_service 

    def handle_get_weather(self): 
        try:
            requested_provider = request.args.get('provider')
            if requested_provider:
                self.controller.provider = get_provider(requested_provider)

            if request.is_json:
                data = request.get_json()
                locations = data.get("locations", [])
                if locations:
                    result = self.controller.get_weather_multi(locations)
                    return jsonify(SuccessResponse(200, "Success", result).to_dict()), 200
               
            city = request.args.get('city')
            lat = request.args.get('lat')
            lon = request.args.get('lon')
            
            if city:
                result = self.controller.get_weather_by_city(city)
            elif lat and lon:
                result = self.controller.get_current_weather(float(lat), float(lon))
            else:
                return jsonify(StatusResponse(400, "Missing parameters").to_dict()), 400

            return jsonify(SuccessResponse(200, "Success", result).to_dict()), 200  
        
        except ValueError as ve:
            return jsonify(StatusResponse(400, str(ve)).to_dict()), 400
        except Exception as e:
            return jsonify(StatusResponse(500, str(e)).to_dict()), 500

    def handle_get_forecast(self):
        try:
            requested_provider = request.args.get('provider')
            if requested_provider:
                self.controller.provider = get_provider(requested_provider)

            city = request.args.get('city')
            lat = request.args.get('lat')
            lon = request.args.get('lon')

            if city:
                result = self.controller.get_forecast_by_city(city)
            elif lat and lon:
                result = self.controller.get_forecast(float(lat), float(lon))
            else:
                return jsonify(StatusResponse(400, "Missing parameters").to_dict()), 400

            return jsonify(SuccessResponse(200, "Success", result).to_dict()), 200

        except ValueError as ve:
            return jsonify(StatusResponse(400, str(ve)).to_dict()), 400
        except Exception as e:
            return jsonify(StatusResponse(500, str(e)).to_dict()), 500