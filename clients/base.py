from abc import ABC, abstractmethod

class WeatherProvider(ABC):

    @abstractmethod
    def get_weather(self, lat, lon):
        pass

    @abstractmethod
    def get_forecast(self, lat, lon):
        pass
