"""
File: ecu_memory_fragmentation_simulator.py
Author: Gandla Bhargavi
Brief: Simulates ECU RAM allocation and external memory fragmentation.
Date: 24-12-2026
"""


class MemoryBlock:
    def __init__(self, allocation_id, module_name, size_kb, is_free):
        self.allocation_id = allocation_id
        self.module_name = module_name
        self.size_kb = size_kb
        self.is_free = is_free


class MemoryFragmentationSimulator:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Memory capacity must be positive")

        self.total_memory_kb = capacity

        self.memory = [
            MemoryBlock(0, "FREE", capacity, True)
        ]

    def allocation_id_exists(self, allocation_id):
        return any(
            not block.is_free
            and block.allocation_id == allocation_id
            for block in self.memory
        )

    def merge_adjacent_free_blocks(self):
        index = 0

        while index < len(self.memory) - 1:
            current = self.memory[index]
            next_block = self.memory[index + 1]

            if current.is_free and next_block.is_free:
                current.size_kb += next_block.size_kb
                self.memory.pop(index + 1)
            else:
                index += 1

    def allocate_memory(self, allocation_id, module, requested_kb):
        if allocation_id <= 0 or requested_kb <= 0 or not module:
            print("Allocation rejected: invalid input")
            return False

        if self.allocation_id_exists(allocation_id):
            print("Allocation rejected: duplicate ID")
            return False

        # First-Fit allocation
        for index, block in enumerate(self.memory):
            if block.is_free and block.size_kb >= requested_kb:

                remaining_kb = block.size_kb - requested_kb

                self.memory[index] = MemoryBlock(
                    allocation_id,
                    module,
                    requested_kb,
                    False
                )

                if remaining_kb > 0:
                    self.memory.insert(
                        index + 1,
                        MemoryBlock(0, "FREE", remaining_kb, True)
                    )

                print(f"Allocated {requested_kb} KB to {module}")
                return True

        if self.get_total_free_memory() >= requested_kb:
            reason = "external fragmentation"
        else:
            reason = "insufficient free memory"

        print(
            f"Allocation failed for {module} "
            f"({requested_kb} KB): {reason}"
        )

        return False

    def release_memory(self, allocation_id):
        for block in self.memory:
            if (
                not block.is_free
                and block.allocation_id == allocation_id
            ):
                print(
                    f"Released {block.size_kb} KB "
                    f"from {block.module_name}"
                )

                block.allocation_id = 0
                block.module_name = "FREE"
                block.is_free = True

                self.merge_adjacent_free_blocks()
                return True

        print("Release failed: allocation ID not found")
        return False

    def get_total_free_memory(self):
        return sum(
            block.size_kb
            for block in self.memory
            if block.is_free
        )

    def get_largest_free_block(self):
        return max(
            (
                block.size_kb
                for block in self.memory
                if block.is_free
            ),
            default=0
        )

    def calculate_fragmentation(self):
        total_free = self.get_total_free_memory()

        if total_free == 0:
            return 0.0

        largest = self.get_largest_free_block()

        return (1 - largest / total_free) * 100

    def display_memory_layout(self):
        print("\nECU MEMORY LAYOUT")
        print("----------------------------------------")

        for block in self.memory:
            if block.is_free:
                print(f"[ FREE : {block.size_kb} KB ]")
            else:
                print(
                    f"[ {block.module_name} : "
                    f"{block.size_kb} KB ]"
                )

        print("----------------------------------------")

    def generate_report(self):
        total_free = self.get_total_free_memory()
        largest = self.get_largest_free_block()
        fragmentation = self.calculate_fragmentation()

        print("\nECU MEMORY FRAGMENTATION REPORT")
        print("----------------------------------------")

        print(f"Total RAM          : {self.total_memory_kb} KB")
        print(f"Total Free RAM     : {total_free} KB")
        print(f"Largest Free Block : {largest} KB")
        print(f"Fragmentation      : {fragmentation:.2f}%")

        if total_free == 0:
            print("Status             : NO FREE MEMORY")
        elif largest < total_free:
            print("Status             : FRAGMENTED MEMORY")
        else:
            print("Status             : CONTIGUOUS FREE MEMORY")

        print("----------------------------------------")


if __name__ == "__main__":

    simulator = MemoryFragmentationSimulator(1000)

    simulator.allocate_memory(101, "EngineControl", 200)
    simulator.allocate_memory(102, "Communication", 100)
    simulator.allocate_memory(103, "Diagnostics", 200)
    simulator.allocate_memory(104, "DataLogger", 300)
    simulator.allocate_memory(105, "TaskManager", 200)

    simulator.release_memory(102)
    simulator.release_memory(104)

    simulator.display_memory_layout()
    simulator.generate_report()

    simulator.allocate_memory(106, "LargeBuffer", 350)

    simulator.release_memory(103)

    simulator.display_memory_layout()
    simulator.generate_report()

    simulator.allocate_memory(106, "LargeBuffer", 350)

    simulator.display_memory_layout()
    simulator.generate_report()