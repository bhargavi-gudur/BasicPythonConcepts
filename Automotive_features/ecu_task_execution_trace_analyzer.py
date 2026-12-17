"""
File: ecu_task_execution_trace_analyzer.py
Author: Gandla Bhargavi
Brief: Records and analyzes automotive ECU task execution traces.
Date: 16-12-2026
"""


class ExecutionTrace:
    def __init__(self, task_name, start_time, end_time):
        self.task_name = task_name
        self.start_time = start_time
        self.end_time = end_time

    def get_duration(self):
        return self.end_time - self.start_time


class ECUExecutionTraceAnalyzer:

    def __init__(self):
        self.traces = []
        self.execution_counts = {}

    def record_execution(
        self,
        task_name,
        start_time,
        end_time
    ):

        if (
            not task_name
            or start_time < 0
            or end_time <= start_time
        ):
            print(f"Invalid execution trace for {task_name}")
            return

        trace = ExecutionTrace(
            task_name,
            start_time,
            end_time
        )

        self.traces.append(trace)

        self.execution_counts[task_name] = (
            self.execution_counts.get(task_name, 0) + 1
        )

        print(
            f"Recorded: {task_name} | "
            f"Start: {start_time} ms | "
            f"End: {end_time} ms"
        )

    def display_chronological_trace(self):

        sorted_traces = sorted(
            self.traces,
            key=lambda trace: (
                trace.start_time,
                trace.task_name
            )
        )

        print("\n===== CHRONOLOGICAL EXECUTION TRACE =====")

        for trace in sorted_traces:

            print(
                f"{trace.task_name} | "
                f"Start: {trace.start_time:.2f} ms | "
                f"End: {trace.end_time:.2f} ms | "
                f"Duration: {trace.get_duration():.2f} ms"
            )

    def detect_overlaps(self):

        print("\n===== OVERLAPPING EXECUTIONS =====")

        overlap_found = False

        for i in range(len(self.traces)):

            for j in range(i + 1, len(self.traces)):

                first = self.traces[i]
                second = self.traces[j]

                overlap = (
                    first.start_time < second.end_time
                    and second.start_time < first.end_time
                )

                if overlap:
                    overlap_found = True

                    print(
                        f"{first.task_name} overlaps with "
                        f"{second.task_name}"
                    )

        if not overlap_found:
            print("No overlapping executions found.")

    def display_summary(self):

        print("\n===== TASK EXECUTION SUMMARY =====")

        for task_name, count in sorted(
            self.execution_counts.items()
        ):
            print(
                f"{task_name} | Executions: {count}"
            )

        print("Total trace records:", len(self.traces))


def main():

    analyzer = ECUExecutionTraceAnalyzer()

    print("===== RECORDING ECU TASK EXECUTIONS =====")

    analyzer.record_execution("EngineControl", 0, 5)
    analyzer.record_execution("SensorProcessing", 3, 8)
    analyzer.record_execution("Communication", 9, 13)
    analyzer.record_execution("Diagnostic", 11, 16)
    analyzer.record_execution("EngineControl", 17, 22)
    analyzer.record_execution("SensorProcessing", 23, 27)

    analyzer.display_chronological_trace()

    analyzer.detect_overlaps()

    analyzer.display_summary()


if __name__ == "__main__":
    main()