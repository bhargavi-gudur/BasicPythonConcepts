"""
File: ecu_diagnostic_snapshot.py
Author: Gandla Bhargavi
Brief: Captures and manages ECU diagnostic data snapshots.
Date: 04-12-2026
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class DiagnosticSnapshot:
    snapshot_id: int
    fault_code: str
    timestamp: str
    operating_data: dict = field(default_factory=dict)


class ISnapshotManager(ABC):

    @abstractmethod
    def capture_snapshot(self, snapshot_id, fault_code, data):
        pass

    @abstractmethod
    def retrieve_snapshot(self, snapshot_id):
        pass

    @abstractmethod
    def display_all_snapshots(self):
        pass


class ECUSnapshotManager(ISnapshotManager):

    def __init__(self):
        self.snapshots = {}

    def capture_snapshot(self, snapshot_id, fault_code, data):
        if (
            snapshot_id <= 0
            or not fault_code
            or not data
            or snapshot_id in self.snapshots
        ):
            print(
                "Snapshot capture rejected: "
                "Invalid or duplicate ID/data"
            )
            return False

        timestamp = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        snapshot = DiagnosticSnapshot(
            snapshot_id,
            fault_code,
            timestamp,
            data.copy()
        )

        self.snapshots[snapshot_id] = snapshot

        print(
            f"Diagnostic snapshot captured: {snapshot_id}"
        )

        return True

    def retrieve_snapshot(self, snapshot_id):
        if snapshot_id not in self.snapshots:
            print(f"Snapshot not found: {snapshot_id}")
            return False

        print("\n--- Retrieved Diagnostic Snapshot ---")

        self._display_snapshot(self.snapshots[snapshot_id])
        return True

    def _display_snapshot(self, snapshot):
        print(f"\nSnapshot ID: {snapshot.snapshot_id}")
        print(f"Fault Code: {snapshot.fault_code}")
        print(f"Timestamp: {snapshot.timestamp}")
        print("Operating Data:")

        for name, value in sorted(snapshot.operating_data.items()):
            print(f"  {name}: {value:g}")

    def display_all_snapshots(self):
        print("\n--- All ECU Diagnostic Snapshots ---")

        if not self.snapshots:
            print("No snapshots available.")
            return

        for snapshot_id in sorted(self.snapshots):
            self._display_snapshot(
                self.snapshots[snapshot_id]
            )

        print(f"\nTotal snapshots: {len(self.snapshots)}")


if __name__ == "__main__":
    manager = ECUSnapshotManager()

    fault_data1 = {
        "VehicleSpeed_kmh": 65,
        "EngineTemperature_C": 115,
        "EngineRPM": 2500,
        "ThrottlePosition_percent": 35
    }

    fault_data2 = {
        "VehicleSpeed_kmh": 40,
        "EngineTemperature_C": 98,
        "EngineRPM": 1800,
        "ThrottlePosition_percent": 20
    }

    print("--- ECU Diagnostic Snapshot Simulation ---")

    manager.capture_snapshot(1001, "P0217", fault_data1)
    manager.capture_snapshot(1002, "P0300", fault_data2)

    # Duplicate ID test
    manager.capture_snapshot(1001, "P0100", fault_data1)

    # Retrieve an existing snapshot
    manager.retrieve_snapshot(1001)

    # Retrieve an unknown snapshot
    manager.retrieve_snapshot(9999)

    manager.display_all_snapshots()