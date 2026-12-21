"""
File: ecu_interrupt_load_analyzer.py
Author: Gandla Bhargavi
Brief: Analyzes interrupt frequency and CPU load in an automotive ECU.
Date: 20-12-2026
"""


class InterruptSource:
    def __init__(self, name, count, execution_time_ms):
        self.name = name
        self.interrupt_count = count
        self.isr_execution_time_ms = execution_time_ms

    def calculate_frequency(self, observation_time_ms):
        observation_seconds = observation_time_ms / 1000
        return self.interrupt_count / observation_seconds

    def calculate_cpu_load(self, observation_time_ms):
        return (
            self.interrupt_count
            * self.isr_execution_time_ms
            / observation_time_ms
        ) * 100

    def display(self, observation_time_ms):
        frequency = self.calculate_frequency(observation_time_ms)
        cpu_load = self.calculate_cpu_load(observation_time_ms)

        print(
            f"{self.name:<20}"
            f"{self.interrupt_count:>12}"
            f"{frequency:>15.2f}"
            f"{cpu_load:>14.2f}%"
        )


class InterruptLoadAnalyzer:
    def __init__(self, observation_time_ms, high_load_threshold):
        self.sources = []
        self.observation_time_ms = observation_time_ms
        self.high_load_threshold = high_load_threshold

    def add_interrupt_source(self, source):
        self.sources.append(source)

    def calculate_total_load(self):
        return sum(
            source.calculate_cpu_load(self.observation_time_ms)
            for source in self.sources
        )

    def analyze(self):
        print("\nAUTOMOTIVE ECU INTERRUPT LOAD REPORT")
        print("------------------------------------------------------")

        print(
            f"{'Interrupt Source':<20}"
            f"{'Count':>12}"
            f"{'Freq(Hz)':>15}"
            f"{'CPU Load':>15}"
        )

        for source in self.sources:
            source.display(self.observation_time_ms)

        total_load = self.calculate_total_load()

        print("------------------------------------------------------")
        print(f"Total Interrupt CPU Load: {total_load:.2f}%")

        if total_load > 100:
            print("Status: INTERRUPT LOAD EXCEEDS CPU CAPACITY")
        elif total_load >= self.high_load_threshold:
            print("Status: HIGH INTERRUPT LOAD")
        else:
            print("Status: NORMAL INTERRUPT LOAD")


if __name__ == "__main__":

    observation_time = 1000.0

    analyzer = InterruptLoadAnalyzer(
        observation_time,
        30.0
    )

    analyzer.add_interrupt_source(
        InterruptSource("Timer Interrupt", 100, 0.02)
    )

    analyzer.add_interrupt_source(
        InterruptSource("CAN Interrupt", 50, 0.05)
    )

    analyzer.add_interrupt_source(
        InterruptSource("ADC Interrupt", 80, 0.03)
    )

    analyzer.add_interrupt_source(
        InterruptSource("UART Interrupt", 40, 0.04)
    )

    analyzer.analyze()