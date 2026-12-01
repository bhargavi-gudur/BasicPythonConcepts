"""
File: ecu_signal_database.py
Author: Gandla Bhargavi
Brief: Stores ECU signal definitions and converts raw values.
Date: 01-12-2026
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class SignalType(Enum):
    INTEGER = "INTEGER"
    FLOAT = "FLOAT"


@dataclass
class SignalDefinition:
    name: str
    unit: str
    data_type: SignalType
    scale: float
    offset: float
    min_raw: float
    max_raw: float


class ISignalDatabase(ABC):

    @abstractmethod
    def register_signal(self, signal):
        pass

    @abstractmethod
    def convert_signal(self, name, raw_value):
        pass

    @abstractmethod
    def display_signals(self):
        pass


class ECUSignalDatabase(ISignalDatabase):

    def __init__(self):
        self.signals = {}

    def register_signal(self, signal):
        if (
            not signal.name
            or signal.scale == 0
            or signal.min_raw > signal.max_raw
            or signal.name in self.signals
        ):
            print(f"Registration failed: {signal.name}")
            return False

        self.signals[signal.name] = signal
        print(f"Signal registered: {signal.name}")
        return True

    def convert_signal(self, name, raw_value):
        if name not in self.signals:
            print(f"Error: Unknown signal {name}")
            return False

        signal = self.signals[name]

        if not signal.min_raw <= raw_value <= signal.max_raw:
            print(f"Error: Raw value out of range for {name}")
            return False

        physical_value = (
            raw_value * signal.scale
        ) + signal.offset

        print(
            f"{name} | Raw: {raw_value:.2f}"
            f" | Physical: {physical_value:.2f}"
            f" {signal.unit}"
        )

        return True

    def display_signals(self):
        print("\n--- ECU Signal Database ---")

        for name in sorted(self.signals):
            signal = self.signals[name]

            print(
                f"Name: {signal.name}"
                f" | Type: {signal.data_type.value}"
                f" | Unit: {signal.unit}"
                f" | Scale: {signal.scale:g}"
                f" | Offset: {signal.offset:g}"
                f" | Raw range: {signal.min_raw:g}"
                f" to {signal.max_raw:g}"
            )


if __name__ == "__main__":
    database = ECUSignalDatabase()

    database.register_signal(
        SignalDefinition(
            "VehicleSpeed", "km/h", SignalType.INTEGER,
            0.1, 0.0, 0.0, 2500.0
        )
    )

    database.register_signal(
        SignalDefinition(
            "EngineTemperature", "C", SignalType.INTEGER,
            1.0, -40.0, 0.0, 215.0
        )
    )

    database.register_signal(
        SignalDefinition(
            "FuelLevel", "%", SignalType.FLOAT,
            0.5, 0.0, 0.0, 200.0
        )
    )

    print("\n--- Signal Conversion ---")

    database.convert_signal("VehicleSpeed", 850)
    database.convert_signal("EngineTemperature", 105)
    database.convert_signal("FuelLevel", 120)

    # Invalid raw value
    database.convert_signal("VehicleSpeed", 3000)

    # Unknown signal
    database.convert_signal("OilPressure", 50)

    database.display_signals()