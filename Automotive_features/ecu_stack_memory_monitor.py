"""
File: ecu_stack_memory_monitor.py
Author: Gandla Bhargavi
Brief: Monitors simulated stack memory usage for automotive ECU tasks.
Date: 26-12-2026
"""


class StackFrame:
    def __init__(self, function_name, memory_kb):
        self.function_name = function_name
        self.memory_kb = memory_kb


class TaskStack:
    def __init__(self, task_name, capacity_kb):
        if not task_name or capacity_kb <= 0:
            raise ValueError("Invalid task stack configuration")

        self.task_name = task_name
        self.stack_capacity_kb = capacity_kb
        self.current_usage_kb = 0
        self.peak_usage_kb = 0
        self.overflow_count = 0

        self.frames = []

    def push_frame(self, function_name, memory_kb):
        if not function_name or memory_kb <= 0:
            print("Rejected: invalid stack frame")
            return False

        available = self.stack_capacity_kb - self.current_usage_kb

        if memory_kb > available:
            self.overflow_count += 1

            print(
                f"STACK OVERFLOW: {self.task_name} "
                f"- {function_name}"
            )
            return False

        frame = StackFrame(function_name, memory_kb)

        self.frames.append(frame)
        self.current_usage_kb += memory_kb

        self.peak_usage_kb = max(
            self.peak_usage_kb,
            self.current_usage_kb
        )

        print(
            f"Stack frame added: {self.task_name} "
            f"-> {function_name} ({memory_kb} KB)"
        )

        return True

    def pop_frame(self):
        if not self.frames:
            print(f"Stack underflow: {self.task_name}")
            return False

        frame = self.frames.pop()

        self.current_usage_kb -= frame.memory_kb

        print(
            f"Stack frame removed: {self.task_name} "
            f"-> {frame.function_name} "
            f"({frame.memory_kb} KB)"
        )

        return True

    def get_available_memory(self):
        return self.stack_capacity_kb - self.current_usage_kb

    def get_utilization(self):
        return (
            self.current_usage_kb / self.stack_capacity_kb
        ) * 100


class StackMemoryMonitor:
    def __init__(self, warning_threshold=80.0):
        if not 0 < warning_threshold <= 100:
            raise ValueError("Invalid warning threshold")

        self.task_stacks = {}
        self.warning_threshold = warning_threshold

    def register_task(self, name, capacity_kb):
        if name in self.task_stacks:
            print(f"Task already registered: {name}")
            return

        stack = TaskStack(name, capacity_kb)
        self.task_stacks[name] = stack

        print(f"Task registered: {name} ({capacity_kb} KB)")

    def function_call(self, task_name, function_name, memory_kb):
        if task_name not in self.task_stacks:
            print(f"Unknown task: {task_name}")
            return False

        return self.task_stacks[task_name].push_frame(
            function_name, memory_kb
        )

    def function_return(self, task_name):
        if task_name not in self.task_stacks:
            print(f"Unknown task: {task_name}")
            return False

        return self.task_stacks[task_name].pop_frame()

    def generate_report(self):
        print("\nECU STACK MEMORY REPORT")

        print("---------------------------------------------------------------")

        print(
            f"{'Task':<20}"
            f"{'Capacity':>12}"
            f"{'Used':>12}"
            f"{'Peak':>12}"
            f"{'Free':>12}"
            f"{'Load':>12}"
        )

        for stack in self.task_stacks.values():
            print(
                f"{stack.task_name:<20}"
                f"{stack.stack_capacity_kb:>12}"
                f"{stack.current_usage_kb:>12}"
                f"{stack.peak_usage_kb:>12}"
                f"{stack.get_available_memory():>12}"
                f"{stack.get_utilization():>11.2f}%"
            )

        print("---------------------------------------------------------------")

        for stack in self.task_stacks.values():

            if stack.overflow_count > 0:
                print(
                    f"{stack.task_name}: STACK OVERFLOW DETECTED "
                    f"({stack.overflow_count} attempt(s))"
                )

            elif stack.get_utilization() >= self.warning_threshold:
                print(f"{stack.task_name}: HIGH STACK USAGE WARNING")

            else:
                print(f"{stack.task_name}: NORMAL STACK USAGE")


if __name__ == "__main__":

    monitor = StackMemoryMonitor(80.0)

    monitor.register_task("EngineControl", 512)
    monitor.register_task("SensorProcessing", 256)

    monitor.function_call("EngineControl", "ReadSensors", 120)
    monitor.function_call("EngineControl", "CalculateTorque", 80)
    monitor.function_call("EngineControl", "UpdateActuator", 100)

    monitor.function_call("SensorProcessing", "ReadADC", 64)
    monitor.function_call("SensorProcessing", "FilterSignal", 96)

    monitor.function_return("EngineControl")

    monitor.function_call("EngineControl", "DeepFunction", 350)

    monitor.generate_report()