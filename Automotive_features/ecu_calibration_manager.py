"""
File: ecu_calibration_manager.py
Author: Gandla Bhargavi
Brief: Manages ECU calibration parameters and validates updates.
Date: 03-12-2026
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class CalibrationParameter:
    name: str
    value: float
    min_value: float
    max_value: float
    unit: str


class ICalibrationManager(ABC):

    @abstractmethod
    def register_parameter(self, parameter):
        pass

    @abstractmethod
    def update_parameter(self, name, new_value):
        pass

    @abstractmethod
    def display_parameters(self):
        pass

    @abstractmethod
    def display_history(self):
        pass


class ECUCalibrationManager(ICalibrationManager):

    def __init__(self):
        self.parameters = {}
        self.calibration_history = []

        self.successful_updates = 0
        self.rejected_updates = 0

    def register_parameter(self, parameter):
        if (
            not parameter.name
            or parameter.min_value > parameter.max_value
            or not (
                parameter.min_value
                <= parameter.value
                <= parameter.max_value
            )
            or parameter.name in self.parameters
        ):
            print(f"Registration failed: {parameter.name}")
            return False

        self.parameters[parameter.name] = parameter

        print(f"Parameter registered: {parameter.name}")

        self.calibration_history.append(
            f"Registered {parameter.name}"
        )

        return True

    def update_parameter(self, name, new_value):
        if name not in self.parameters:
            self.rejected_updates += 1

            print(f"Update rejected: Unknown parameter {name}")

            self.calibration_history.append(
                f"Rejected update: Unknown parameter {name}"
            )

            return False

        parameter = self.parameters[name]

        if not parameter.min_value <= new_value <= parameter.max_value:
            self.rejected_updates += 1

            print(
                f"Update rejected: {name} value {new_value:g} "
                f"is outside allowed range "
                f"[{parameter.min_value:g}, "
                f"{parameter.max_value:g}]"
            )

            self.calibration_history.append(
                f"Rejected update: {name}"
            )

            return False

        old_value = parameter.value
        parameter.value = new_value

        self.successful_updates += 1

        print(
            f"Calibration updated: {name} | "
            f"{old_value:g} -> {new_value:g} {parameter.unit}"
        )

        self.calibration_history.append(
            f"{name}: {old_value:g} -> {new_value:g}"
        )

        return True

    def display_parameters(self):
        print("\n--- ECU Calibration Parameters ---")

        for name in sorted(self.parameters):
            parameter = self.parameters[name]

            print(
                f"Name: {parameter.name} "
                f"| Value: {parameter.value:.2f} "
                f"{parameter.unit} "
                f"| Allowed range: "
                f"{parameter.min_value:.2f} to "
                f"{parameter.max_value:.2f}"
            )

        print(f"\nSuccessful updates: {self.successful_updates}")
        print(f"Rejected updates: {self.rejected_updates}")

    def display_history(self):
        print("\n--- Calibration History ---")

        for event in self.calibration_history:
            print(event)


if __name__ == "__main__":
    manager = ECUCalibrationManager()

    manager.register_parameter(
        CalibrationParameter(
            "IdleSpeedTarget", 800, 600, 1200, "RPM"
        )
    )

    manager.register_parameter(
        CalibrationParameter(
            "CoolantTempLimit", 105, 80, 120, "C"
        )
    )

    manager.register_parameter(
        CalibrationParameter(
            "ThrottleLimit", 90, 0, 100, "%"
        )
    )

    print("\n--- Calibration Updates ---")

    manager.update_parameter("IdleSpeedTarget", 850)
    manager.update_parameter("CoolantTempLimit", 110)
    manager.update_parameter("ThrottleLimit", 120)

    # Unknown parameter
    manager.update_parameter("OilPressureLimit", 50)

    manager.display_parameters()
    manager.display_history()