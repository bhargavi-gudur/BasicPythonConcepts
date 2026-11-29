"""
File: ecu_resource_manager.py
Author: Gandla Bhargavi
Brief: Manages shared resource ownership inside an automotive ECU.
Date: 28-11-2026
"""

from abc import ABC, abstractmethod


class IResourceManager(ABC):
    @abstractmethod
    def register_resource(self, resource_name):
        pass

    @abstractmethod
    def acquire(self, task_name, resource_name):
        pass

    @abstractmethod
    def release(self, task_name, resource_name):
        pass

    @abstractmethod
    def display_status(self):
        pass


class ECUResourceManager(IResourceManager):
    def __init__(self):
        self.resources = {}
        self.event_log = []

    def register_resource(self, resource_name):
        if resource_name in self.resources:
            print(f"Resource already registered: {resource_name}")
            return

        self.resources[resource_name] = {
            "owner": None,
            "successful_acquisitions": 0,
            "rejected_requests": 0
        }

        print(f"Registered: {resource_name}")

    def acquire(self, task_name, resource_name):
        if resource_name not in self.resources:
            print(f"Acquire failed: Unknown resource {resource_name}")
            self.event_log.append(
                f"Unknown resource request: {resource_name}"
            )
            return False

        resource = self.resources[resource_name]

        if resource["owner"] is not None:
            resource["rejected_requests"] += 1

            print(
                f"Access denied: {task_name} cannot acquire "
                f"{resource_name} (owned by {resource['owner']})"
            )

            self.event_log.append(
                f"{task_name} denied {resource_name}"
            )
            return False

        resource["owner"] = task_name
        resource["successful_acquisitions"] += 1

        print(f"Access granted: {task_name} acquired {resource_name}")

        self.event_log.append(
            f"{task_name} acquired {resource_name}"
        )
        return True

    def release(self, task_name, resource_name):
        if resource_name not in self.resources:
            print(f"Release failed: Unknown resource {resource_name}")
            return False

        resource = self.resources[resource_name]

        if resource["owner"] != task_name:
            print(
                f"Release denied: {task_name} is not the owner "
                f"of {resource_name}"
            )

            self.event_log.append(
                f"{task_name} invalid release {resource_name}"
            )
            return False

        resource["owner"] = None

        print(f"Released: {task_name} released {resource_name}")

        self.event_log.append(
            f"{task_name} released {resource_name}"
        )
        return True

    def display_status(self):
        print("\n--- ECU Resource Status ---")

        for name in sorted(self.resources):
            resource = self.resources[name]
            owner = resource["owner"] or "Available"

            print(
                f"Resource: {name} | Owner: {owner}"
                f" | Successful acquisitions: "
                f"{resource['successful_acquisitions']}"
                f" | Rejected requests: "
                f"{resource['rejected_requests']}"
            )

    def display_event_log(self):
        print("\n--- Resource Event Log ---")

        for event in self.event_log:
            print(event)


if __name__ == "__main__":
    manager = ECUResourceManager()

    manager.register_resource("DiagnosticChannel")
    manager.register_resource("SharedMemoryBuffer")
    manager.register_resource("CANInterface")

    print("\n--- Resource Access Simulation ---")

    manager.acquire("TaskA", "DiagnosticChannel")
    manager.acquire("TaskB", "DiagnosticChannel")

    manager.release("TaskA", "DiagnosticChannel")

    manager.acquire("TaskB", "DiagnosticChannel")

    manager.release("TaskA", "DiagnosticChannel")

    manager.acquire("TaskC", "CANInterface")

    manager.display_status()
    manager.display_event_log()