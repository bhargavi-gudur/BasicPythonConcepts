"""
File: dtc_persistence_manager.py
Author: Gandla Bhargavi
Brief: Automotive ECU Diagnostic Trouble Code Persistence Manager
Date: 29-12-2026
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum


class DtcStatus(Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    CLEARED = "Cleared"


@dataclass
class DtcRecord:
    code: str
    description: str
    occurrence_count: int
    status: DtcStatus
    active: bool


# Abstract storage interface
class StorageBackend(ABC):

    @abstractmethod
    def save(self, record):
        pass

    @abstractmethod
    def load_all(self):
        pass


# Simulated non-volatile memory
class InMemoryNvm(StorageBackend):

    def __init__(self):
        self.records = {}

    def save(self, record):
        self.records[record.code] = record

    def load_all(self):
        return list(self.records.values())


# Runtime DTC manager
class DtcManager:

    def __init__(self, storage):
        self.storage = storage
        self.runtime_records = {}

        # Restore persistent records
        for record in self.storage.load_all():
            self.runtime_records[record.code] = record

    def report_fault(self, code, description):

        if code not in self.runtime_records:
            record = DtcRecord(
                code=code,
                description=description,
                occurrence_count=1,
                status=DtcStatus.PENDING,
                active=True
            )

            self.runtime_records[code] = record

        else:
            record = self.runtime_records[code]

            record.occurrence_count += 1
            record.active = True

            if record.occurrence_count >= 2:
                record.status = DtcStatus.CONFIRMED
            else:
                record.status = DtcStatus.PENDING

        self.storage.save(self.runtime_records[code])

        print(f"Fault recorded: {code}")

    def clear_fault(self, code):

        if code not in self.runtime_records:
            print(f"DTC not found: {code}")
            return

        record = self.runtime_records[code]

        record.active = False
        record.status = DtcStatus.CLEARED

        self.storage.save(record)

        print(f"DTC cleared: {code}")

    def display_all(self):

        print("\n--- DTC Records ---")

        if not self.runtime_records:
            print("No DTC records available.")
            return

        for code in sorted(self.runtime_records):
            record = self.runtime_records[code]

            print(f"Code: {record.code}")
            print(f"Description: {record.description}")
            print(f"Occurrences: {record.occurrence_count}")
            print(f"Status: {record.status.value}")
            print(f"Active: {'Yes' if record.active else 'No'}")
            print()


def main():

    # Storage survives simulated restarts
    nvm = InMemoryNvm()

    print("=== ECU Runtime 1 ===")

    manager = DtcManager(nvm)

    manager.report_fault(
        "P0101", "Mass Air Flow Sensor Range Fault"
    )

    manager.report_fault(
        "P0101", "Mass Air Flow Sensor Range Fault"
    )

    manager.display_all()

    # Simulated restart: create a new runtime manager
    print("\n=== Simulated ECU Restart ===")

    manager = DtcManager(nvm)

    print("Restored records after restart:")
    manager.display_all()

    manager.clear_fault("P0101")

    print("After clearing the fault:")
    manager.display_all()

    # Simulate another restart
    print("\n=== Second Simulated Restart ===")

    manager = DtcManager(nvm)

    print("Restored cleared status:")
    manager.display_all()


if __name__ == "__main__":
    main()