import pytest
from providers.base import WeatherProvider

def test_cannot_instantiate_base_provider():
    with pytest.raises(TypeError):
        provider = WeatherProvider()

def test_subclass_must_implement_get_current_weather():
    class IncompleteProvider(WeatherProvider):
        pass

    with pytest.raises(TypeError):
        provider = IncompleteProvider()
        