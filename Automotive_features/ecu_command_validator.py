"""
File: ecu_command_validator.py
Author: Gandla Bhargavi
Brief: Validates incoming automotive ECU control commands.
Date: 06-12-2026
"""

from abc import ABC, abstractmethod


class Command:
    def __init__(self, command_type, value, sequence):
        self.command_type = command_type
        self.value = value
        self.sequence = sequence


class CommandRule(ABC):
    def __init__(self, minimum, maximum):
        self.minimum = minimum
        self.maximum = maximum

    @abstractmethod
    def validate(self, value):
        pass


class RangeRule(CommandRule):
    def validate(self, value):
        return self.minimum <= value <= self.maximum


class ECUCommandValidator:
    def __init__(self):
        self.rules = {
            "FAN_SPEED": RangeRule(0, 100),
            "IDLE_RPM": RangeRule(600, 1500),
            "THROTTLE": RangeRule(0, 100)
        }

        self.last_sequence = {}
        self.accepted_count = 0
        self.rejected_count = 0

    def validate_command(self, command):
        command_type = command.command_type

        if command_type not in self.rules:
            print(f"{command_type}: Unknown command")
            self.rejected_count += 1
            return False

        if not self.rules[command_type].validate(command.value):
            print(f"{command_type}: Invalid parameter")
            self.rejected_count += 1
            return False

        previous = self.last_sequence.get(command_type)

        if previous is not None and command.sequence <= previous:
            print(f"{command_type}: Invalid sequence number")
            self.rejected_count += 1
            return False

        self.last_sequence[command_type] = command.sequence

        print(f"{command_type}: Command accepted")
        self.accepted_count += 1
        return True

    def display_statistics(self):
        print("\nAccepted commands:", self.accepted_count)
        print("Rejected commands:", self.rejected_count)


def main():
    ecu = ECUCommandValidator()

    commands = [
        Command("FAN_SPEED", 75, 1),
        Command("IDLE_RPM", 900, 1),
        Command("THROTTLE", 120, 1),
        Command("FAN_SPEED", 80, 1),
        Command("UNKNOWN", 50, 1),
        Command("THROTTLE", 60, 2)
    ]

    for command in commands:
        ecu.validate_command(command)

    ecu.display_statistics()


if __name__ == "__main__":
    main()