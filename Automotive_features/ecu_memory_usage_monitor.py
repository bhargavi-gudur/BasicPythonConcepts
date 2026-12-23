"""
File: ecu_memory_usage_monitor.py
Author: Gandla Bhargavi
Brief: Monitors simulated ECU RAM allocation and utilization.
Date: 22-12-2026
"""


class MemoryBlock:
    def __init__(self, module_name, size_kb):
        self.module_name = module_name
        self.size_kb = size_kb


class MemoryUsageMonitor:
    def __init__(self, total_memory_kb, warning_threshold):
        if total_memory_kb <= 0:
            raise ValueError("Invalid memory capacity")

        if not 0 < warning_threshold <= 100:
            raise ValueError("Invalid warning threshold")

        self.total_memory_kb = total_memory_kb
        self.used_memory_kb = 0
        self.peak_memory_kb = 0
        self.warning_threshold = warning_threshold
        self.allocations = {}

    def allocate_memory(self, allocation_id, module, size_kb):
        if size_kb <= 0:
            print("Allocation rejected: invalid size")
            return False

        if allocation_id in self.allocations:
            print("Allocation rejected: duplicate ID")
            return False

        if size_kb > self.get_available_memory():
            print("Allocation rejected: insufficient RAM")
            return False

        self.allocations[allocation_id] = MemoryBlock(
            module, size_kb
        )

        self.used_memory_kb += size_kb

        self.peak_memory_kb = max(
            self.peak_memory_kb,
            self.used_memory_kb
        )

        print(f"Allocated {size_kb} KB to {module}")
        return True

    def release_memory(self, allocation_id):
        if allocation_id not in self.allocations:
            print("Release rejected: ID not found")
            return False

        block = self.allocations.pop(allocation_id)
        self.used_memory_kb -= block.size_kb

        print(
            f"Released {block.size_kb} KB "
            f"from {block.module_name}"
        )

        return True

    def get_available_memory(self):
        return self.total_memory_kb - self.used_memory_kb

    def calculate_utilization(self):
        return (
            self.used_memory_kb / self.total_memory_kb
        ) * 100

    def generate_report(self):
        utilization = self.calculate_utilization()

        print("\nECU MEMORY USAGE REPORT")
        print("----------------------------------------")

        print(f"Total RAM       : {self.total_memory_kb} KB")
        print(f"Used RAM        : {self.used_memory_kb} KB")
        print(f"Available RAM   : {self.get_available_memory()} KB")
        print(f"Peak RAM Usage  : {self.peak_memory_kb} KB")
        print(f"Active Blocks   : {len(self.allocations)}")
        print(f"RAM Utilization : {utilization:.2f}%")

        print("----------------------------------------")

        if utilization >= self.warning_threshold:
            print("Status: HIGH MEMORY USAGE")
        else:
            print("Status: NORMAL MEMORY USAGE")


if __name__ == "__main__":
    monitor = MemoryUsageMonitor(1024, 80.0)

    monitor.allocate_memory(101, "Communication", 200)
    monitor.allocate_memory(102, "Diagnostics", 150)
    monitor.allocate_memory(103, "Event Logger", 300)
    monitor.allocate_memory(104, "Task Scheduler", 200)

    monitor.generate_report()

    monitor.release_memory(103)
    monitor.generate_report()

    monitor.allocate_memory(105, "Data Buffer", 600)
    monitor.allocate_memory(101, "Temporary Buffer", 50)