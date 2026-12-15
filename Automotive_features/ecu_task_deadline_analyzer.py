"""
File: ecu_task_deadline_analyzer.py
Author: Gandla Bhargavi
Brief: Analyzes ECU task completion times and detects deadline misses.
Date: 14-12-2026
"""


class TaskResult:
    def __init__(
        self,
        task_name,
        release_time,
        completion_time,
        deadline
    ):
        self.task_name = task_name
        self.release_time = release_time
        self.completion_time = completion_time
        self.deadline = deadline

        self.response_time = completion_time - release_time
        self.deadline_missed = self.response_time > deadline


class ECUTaskDeadlineAnalyzer:

    def __init__(self):
        self.task_deadlines = {}
        self.results = []

        self.successful_count = 0
        self.missed_count = 0

    def register_task(self, task_name, deadline):

        if deadline <= 0:
            print(f"Invalid deadline for {task_name}")
            return

        if task_name in self.task_deadlines:
            print(f"Task already registered: {task_name}")
            return

        self.task_deadlines[task_name] = deadline

        print(
            f"Registered: {task_name} | "
            f"Deadline: {deadline} ms"
        )

    def analyze_task(
        self,
        task_name,
        release_time,
        completion_time
    ):

        if task_name not in self.task_deadlines:
            print(f"Unknown task: {task_name}")
            return

        if completion_time < release_time:
            print(f"Invalid timestamps for {task_name}")
            return

        deadline = self.task_deadlines[task_name]

        result = TaskResult(
            task_name,
            release_time,
            completion_time,
            deadline
        )

        self.results.append(result)

        if result.deadline_missed:
            self.missed_count += 1

            print(
                f"{task_name}: DEADLINE MISSED | "
                f"Response time: {result.response_time} ms | "
                f"Deadline: {deadline} ms"
            )
        else:
            self.successful_count += 1

            print(
                f"{task_name}: DEADLINE MET | "
                f"Response time: {result.response_time} ms | "
                f"Deadline: {deadline} ms"
            )

    def display_report(self):

        total = self.successful_count + self.missed_count

        miss_percentage = (
            (self.missed_count / total) * 100
            if total > 0 else 0.0
        )

        print("\n===== DEADLINE ANALYSIS REPORT =====")

        print("Tasks analyzed:", total)
        print("Deadlines met:", self.successful_count)
        print("Deadlines missed:", self.missed_count)

        print(f"Miss percentage: {miss_percentage:.2f}%")


def main():

    analyzer = ECUTaskDeadlineAnalyzer()

    print("===== TASK REGISTRATION =====")

    analyzer.register_task("EngineControl", 10.0)
    analyzer.register_task("SensorProcessing", 20.0)
    analyzer.register_task("Communication", 30.0)
    analyzer.register_task("Diagnostic", 50.0)

    print("\n===== DEADLINE ANALYSIS =====")

    analyzer.analyze_task("EngineControl", 100, 108)
    analyzer.analyze_task("SensorProcessing", 200, 225)
    analyzer.analyze_task("Communication", 300, 325)
    analyzer.analyze_task("Diagnostic", 400, 455)

    analyzer.display_report()


if __name__ == "__main__":
    main()