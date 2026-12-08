"""
File: ecu_startup_dependency_manager.py
Author: Gandla Bhargavi
Brief: Manages automotive ECU software startup dependencies.
Date: 07-12-2026
"""

from abc import ABC, abstractmethod


class ECUComponent(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def initialize(self):
        pass


class SoftwareComponent(ECUComponent):

    def initialize(self):
        print(f"{self.name} initialized successfully")


class ECUStartupManager:

    def __init__(self):
        self.components = {}
        self.dependencies = {}

    def register_component(self, name, component, required_components):

        if name in self.components:
            print(f"Duplicate component: {name}")
            return False

        self.components[name] = component
        self.dependencies[name] = required_components

        return True

    def generate_startup_order(self):

        in_degree = {
            name: 0 for name in self.components
        }

        dependents = {
            name: [] for name in self.components
        }

        # Build dependency graph.
        for component, required in self.dependencies.items():

            for dependency in required:

                if dependency not in self.components:
                    print(
                        f"Missing dependency: {dependency} "
                        f"required by {component}"
                    )
                    return None

                in_degree[component] += 1
                dependents[dependency].append(component)

        # Start with components having no dependencies.
        ready = sorted([
            name for name, degree in in_degree.items()
            if degree == 0
        ])

        startup_order = []

        while ready:

            current = ready.pop(0)
            startup_order.append(current)

            for dependent in dependents[current]:

                in_degree[dependent] -= 1

                if in_degree[dependent] == 0:
                    ready.append(dependent)
                    ready.sort()

        # Check for circular dependencies.
        if len(startup_order) != len(self.components):
            print("Circular dependency detected!")
            return None

        return startup_order

    def start_ecu(self):

        print("\nChecking ECU startup dependencies...")

        startup_order = self.generate_startup_order()

        if startup_order is None:
            print("ECU startup aborted.")
            return

        print("\nGenerated startup order:")

        for name in startup_order:
            print(name)

        print("\nInitializing ECU components:")

        for name in startup_order:
            self.components[name].initialize()

        print("\nECU startup completed successfully.")


def main():

    manager = ECUStartupManager()

    manager.register_component(
        "PowerManager",
        SoftwareComponent("PowerManager"),
        []
    )

    manager.register_component(
        "Communication",
        SoftwareComponent("Communication"),
        []
    )

    manager.register_component(
        "SensorInterface",
        SoftwareComponent("SensorInterface"),
        ["PowerManager"]
    )

    manager.register_component(
        "DiagnosticService",
        SoftwareComponent("DiagnosticService"),
        ["Communication", "PowerManager"]
    )

    manager.register_component(
        "ApplicationController",
        SoftwareComponent("ApplicationController"),
        ["SensorInterface", "DiagnosticService"]
    )

    manager.start_ecu()


if __name__ == "__main__":
    main()