"""
File: ecu_resource_conflict_detector.py
Author: Gandla Bhargavi
Brief: Detects runtime conflicts when ECU tasks access shared resources.
Date: 09-12-2026
"""


class Resource:
    def __init__(self, name):
        self.name = name
        self.owner = None

    def acquire(self, task_name):
        if self.owner is not None:
            print(
                f"CONFLICT: {self.name} is already "
                f"used by {self.owner}"
            )
            return False

        self.owner = task_name

        print(f"{task_name} acquired {self.name}")
        return True

    def release(self, task_name):
        if self.owner != task_name:
            print(
                f"INVALID RELEASE: {task_name} does not "
                f"own {self.name}"
            )
            return False

        print(f"{task_name} released {self.name}")

        self.owner = None
        return True


class ECUResourceConflictDetector:
    def __init__(self):
        self.resources = {}
        self.registered_tasks = set()

        self.successful_access = 0
        self.conflict_count = 0
        self.invalid_release_count = 0

    def register_resource(self, name):
        if name in self.resources:
            print(f"Resource already registered: {name}")
            return

        self.resources[name] = Resource(name)
        print(f"Registered resource: {name}")

    def register_task(self, task_name):
        self.registered_tasks.add(task_name)

    def acquire_resource(self, task_name, resource_name):

        if task_name not in self.registered_tasks:
            print(f"UNKNOWN TASK: {task_name}")
            return

        if resource_name not in self.resources:
            print(f"UNKNOWN RESOURCE: {resource_name}")
            return

        result = self.resources[resource_name].acquire(task_name)

        if result:
            self.successful_access += 1
        else:
            self.conflict_count += 1

    def release_resource(self, task_name, resource_name):

        if task_name not in self.registered_tasks:
            print(f"UNKNOWN TASK: {task_name}")
            return

        if resource_name not in self.resources:
            print(f"UNKNOWN RESOURCE: {resource_name}")
            return

        result = self.resources[resource_name].release(task_name)

        if not result:
            self.invalid_release_count += 1

    def display_statistics(self):
        print("\n===== ECU RESOURCE STATISTICS =====")
        print("Successful accesses:", self.successful_access)
        print("Resource conflicts:", self.conflict_count)
        print("Invalid releases:", self.invalid_release_count)


def main():

    ecu = ECUResourceConflictDetector()

    ecu.register_resource("CAN_INTERFACE")
    ecu.register_resource("DIAGNOSTIC_BUFFER")

    ecu.register_task("CommunicationTask")
    ecu.register_task("DiagnosticTask")
    ecu.register_task("LoggingTask")

    print("\n===== RESOURCE ACCESS SIMULATION =====")

    ecu.acquire_resource(
        "CommunicationTask", "CAN_INTERFACE"
    )

    ecu.acquire_resource(
        "DiagnosticTask", "CAN_INTERFACE"
    )

    ecu.release_resource(
        "CommunicationTask", "CAN_INTERFACE"
    )

    ecu.acquire_resource(
        "DiagnosticTask", "CAN_INTERFACE"
    )

    ecu.release_resource(
        "LoggingTask", "CAN_INTERFACE"
    )

    ecu.release_resource(
        "DiagnosticTask", "CAN_INTERFACE"
    )

    ecu.display_statistics()


if __name__ == "__main__":
    main()