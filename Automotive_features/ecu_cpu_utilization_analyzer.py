"""
File: ecu_cpu_utilization_analyzer.py
Author: Gandla Bhargavi
Brief: Estimates periodic automotive ECU task CPU utilization.
Date: 18-12-2026
"""


class EcuTask:
    def __init__(self, name, execution_time_ms, period_ms):
        self.name = name
        self.execution_time_ms = execution_time_ms
        self.period_ms = period_ms

    def calculate_utilization(self):
        return (self.execution_time_ms / self.period_ms) * 100

    def display(self):
        print(
            f"{self.name:<22}"
            f"{self.execution_time_ms:>12.2f}"
            f"{self.period_ms:>12.2f}"
            f"{self.calculate_utilization():>14.2f}%"
        )


class CpuUtilizationAnalyzer:
    def __init__(self, high_load_threshold=70.0):
        self.tasks = []
        self.high_load_threshold = high_load_threshold

    def add_task(self, task):
        self.tasks.append(task)

    def calculate_total_utilization(self):
        return sum(
            task.calculate_utilization()
            for task in self.tasks
        )

    def analyze(self):
        print("\nECU TASK CPU UTILIZATION REPORT")
        print("-----------------------------------------------")

        print(
            f"{'Task':<22}"
            f"{'Exec(ms)':>12}"
            f"{'Period(ms)':>12}"
            f"{'Utilization':>15}"
        )

        for task in self.tasks:
            task.display()

        total = self.calculate_total_utilization()

        print("-----------------------------------------------")
        print(f"Total Estimated CPU Load: {total:.2f}%")

        if total > 100:
            print("Status: OVERLOAD - exceeds single-core capacity")
        elif total >= self.high_load_threshold:
            print("Status: HIGH CPU LOAD")
        else:
            print("Status: NORMAL CPU LOAD")


if __name__ == "__main__":
    analyzer = CpuUtilizationAnalyzer(70.0)

    analyzer.add_task(EcuTask("EngineControl", 2.0, 10.0))
    analyzer.add_task(EcuTask("SensorProcessing", 3.0, 20.0))
    analyzer.add_task(EcuTask("Communication", 1.0, 10.0))
    analyzer.add_task(EcuTask("Diagnostics", 4.0, 100.0))

    analyzer.analyze()