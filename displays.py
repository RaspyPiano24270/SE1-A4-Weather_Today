from subject import Observer, DisplayElement
from typing import Any

# (Optional) Example of a legacy display that uses the pushed data
class CurrentConditionsDisplay(Observer, DisplayElement):
    def __init__(self, weather_data: Any) -> None:
        self.weather_data = weather_data
        self.temperature = 0.0
        self.humidity = 0.0
        weather_data.register_observer(self)

    def update(self, temperature: float, humidity: float, pressure: float) -> None:
        self.temperature = temperature
        self.humidity = humidity
        self.display()

    def display(self) -> None:
        print(f"Current conditions: {self.temperature:.1f}° and {self.humidity:.1f}% humidity")

# NEW display that PULLS wind, dew point, and UV
class WeatherTodayDisplay(Observer, DisplayElement):
    def __init__(self, weather_data: Any) -> None:
        self.weather_data = weather_data
        self.wind = 0.0
        self.dew_point = 0.0
        self.uv_index = 0.0
        weather_data.register_observer(self)

    def update(self, temperature: float, humidity: float, pressure: float) -> None:
        # Pull new values from the subject to avoid changing the Observer interface
        # Duck-typing: just needs getters
        self.wind = self.weather_data.get_wind()
        self.dew_point = self.weather_data.get_dew_point()
        self.uv_index = self.weather_data.get_uv_index()
        self.display()

    def display(self) -> None:
        print(f"Weather Today: Wind = {self.wind:.1f} mph, "
              f"Dew Point = {self.dew_point:.1f}°, UV Index = {self.uv_index:.1f}")
