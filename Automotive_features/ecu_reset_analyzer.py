"""
File: ecu_reset_analyzer.py
Author: Gandla Bhargavi
Brief: Automotive ECU Boot Reason and Reset Cause Analyzer
Date: 01-01-2027
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class ResetCause(Enum):
    POWER_ON = "Power-On Reset"
    WATCHDOG = "Watchdog Reset"
    SOFTWARE = "Software Reset"
    EXTERNAL = "External Reset"
    BROWNOUT = "Brownout Reset"


@dataclass
class ResetEvent:
    event_id: int
    cause: ResetCause
    description: str


# Abstract storage interface
class ResetStorage(ABC):

    @abstractmethod
    def save(self, event):
        pass

    @abstractmethod
    def load_all(self):
        pass


# Simulated persistent storage
class InMemoryResetStorage(ResetStorage):

    def __init__(self):
        self.events = []

    def save(self, event):
        self.events.append(event)

    def load_all(self):
        return list(self.events)


class EcuResetAnalyzer:

    def __init__(self, storage):

        self.storage = storage
        self.reset_counters = {
            cause: 0 for cause in ResetCause
        }

        self.next_event_id = 1

        # Restore previous reset history
        for event in self.storage.load_all():

            self.reset_counters[event.cause] += 1

            self.next_event_id = max(
                self.next_event_id,
                event.event_id + 1
            )

    def record_reset(self, cause):

        event = ResetEvent(
            event_id=self.next_event_id,
            cause=cause,
            description=cause.value
        )

        self.next_event_id += 1

        self.storage.save(event)

        self.reset_counters[cause] += 1

        print(f"Reset detected: {event.description}")

    def display_history(self):

        print("\n--- ECU Reset History ---")

        events = self.storage.load_all()

        if not events:
            print("No reset history available.")
            return

        for event in events:
            print(
                f"Event ID: {event.event_id} | "
                f"Cause: {event.description}"
            )

    def display_statistics(self):

        print("\n--- Reset Statistics ---")

        for cause in ResetCause:
            print(
                f"{cause.value}: "
                f"{self.reset_counters[cause]}"
            )

    def analyze_watchdog_resets(self):

        count = self.reset_counters[ResetCause.WATCHDOG]

        print("\n--- Watchdog Reset Analysis ---")

        if count >= 3:
            print("WARNING: Repeated watchdog resets detected!")
        elif count > 0:
            print(f"Watchdog resets recorded: {count}")
        else:
            print("No watchdog resets detected.")


def main():

    persistent_storage = InMemoryResetStorage()

    print("===== ECU FIRST BOOT =====")

    ecu = EcuResetAnalyzer(persistent_storage)

    ecu.record_reset(ResetCause.POWER_ON)
    ecu.record_reset(ResetCause.WATCHDOG)
    ecu.record_reset(ResetCause.SOFTWARE)
    ecu.record_reset(ResetCause.WATCHDOG)

    ecu.display_history()
    ecu.display_statistics()
    ecu.analyze_watchdog_resets()

    print("\n===== ECU RESTART =====")

    # Create a new analyzer using the same storage
    ecu = EcuResetAnalyzer(persistent_storage)

    ecu.record_reset(ResetCause.BROWNOUT)
    ecu.record_reset(ResetCause.WATCHDOG)

    ecu.display_history()
    ecu.display_statistics()
    ecu.analyze_watchdog_resets()


if __name__ == "__main__":
    main()