from __future__ import annotations
from typing import List, Optional
from subject import Subject, Observer

class WeatherData(Subject):
    def __init__(self) -> None:
        self._observers: List[Observer] = []
        self._temperature: float = 0.0
        self._humidity: float = 0.0
        self._pressure: float = 0.0

        # NEW fields
        self._wind: float = 0.0
        self._dew_point: float = 0.0
        self._uv_index: float = 0.0

    # Subject methods
    def register_observer(self, o: Observer) -> None:
        self._observers.append(o)

    def remove_observer(self, o: Observer) -> None:
        try:
            self._observers.remove(o)
        except ValueError:
            pass

    def notify_observers(self) -> None:
        # Keep original push signature (temp, humidity, pressure)
        for obs in list(self._observers):
            obs.update(self._temperature, self._humidity, self._pressure)

    def measurements_changed(self) -> None:
        self.notify_observers()

    # ORIGINAL-style update (backward compatible)
    def set_measurements(self, temperature: float, humidity: float, pressure: float,
                         *, wind: Optional[float] = None,
                         dew_point: Optional[float] = None,
                         uv_index: Optional[float] = None) -> None:
        """
        Usage:
          set_measurements(t, h, p)                    # legacy 3-arg
          set_measurements(t, h, p, wind=..., dew_point=..., uv_index=...)  # extended
        """
        self._temperature = temperature
        self._humidity = humidity
        self._pressure = pressure

        if wind is not None:
            self._wind = wind
        if dew_point is not None:
            self._dew_point = dew_point
        if uv_index is not None:
            self._uv_index = uv_index

        self.measurements_changed()

    # Pull getters (old + new)
    def get_temperature(self) -> float: return self._temperature
    def get_humidity(self) -> float: return self._humidity
    def get_pressure(self) -> float: return self._pressure

    def get_wind(self) -> float: return self._wind
    def get_dew_point(self) -> float: return self._dew_point
    def get_uv_index(self) -> float: return self._uv_index
