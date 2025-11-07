from weather_data import WeatherData
from displays import CurrentConditionsDisplay, WeatherTodayDisplay

def main() -> None:
    weather_data = WeatherData()

    current_display = CurrentConditionsDisplay(weather_data)

    today_display = WeatherTodayDisplay(weather_data)

    weather_data.set_measurements(80.0, 65.0, 30.4)

    weather_data.set_measurements(82.0, 70.0, 29.2, wind=12.5, dew_point=66.0, uv_index=7.0)
    weather_data.set_measurements(78.0, 90.0, 29.2, wind=8.0, dew_point=73.2, uv_index=9.5)

if __name__ == "__main__":
    main()