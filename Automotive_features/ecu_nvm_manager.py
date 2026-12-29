"""
File: ecu_nvm_manager.py
Author: Gandla Bhargavi
Brief: Simulates persistent ECU NVM records and integrity validation.
Date: 28-12-2026
"""


class NvmRecord:
    def __init__(self, record_id, data):
        self.record_id = record_id
        self.data = list(data)
        self.checksum = self.calculate_checksum()
        self.write_count = 1
        self.valid = True

    def calculate_checksum(self):
        return sum(self.data) % 256

    def verify_checksum(self):
        return self.checksum == self.calculate_checksum()

    def is_valid(self):
        return self.valid and self.verify_checksum()

    def update_data(self, new_data):
        self.data = list(new_data)
        self.checksum = self.calculate_checksum()
        self.write_count += 1
        self.valid = True

    def display(self):
        print(f"Record ID: {self.record_id}")
        print(f"Data: {' '.join(map(str, self.data))}")
        print(f"Checksum: {self.checksum}")
        print(f"Write Count: {self.write_count}")

        status = "VALID" if self.is_valid() else "CORRUPTED"
        print(f"Integrity: {status}")

    def simulate_corruption(self):
        if self.data:
            self.data[0] ^= 0x01


class NvmManager:
    def __init__(self):
        self.records = {}

    def write_record(self, record_id, data):
        if record_id <= 0 or not data:
            print("Write rejected: invalid record")
            return False

        if any(not isinstance(x, int) or not 0 <= x <= 255
               for x in data):
            print("Write rejected: invalid byte value")
            return False

        if record_id not in self.records:
            self.records[record_id] = NvmRecord(record_id, data)
        else:
            self.records[record_id].update_data(data)

        print(f"NVM write successful: Record {record_id}")
        return True

    def read_record(self, record_id):
        if record_id not in self.records:
            print("Read failed: Record not found")
            return False

        record = self.records[record_id]

        if not record.is_valid():
            print("Read failed: Checksum mismatch")
            return False

        print("\nNVM RECORD DATA")
        record.display()
        return True

    def simulate_interrupted_write(self, record_id, new_data):
        if record_id not in self.records:
            print("Interrupted write failed: Record not found")
            return False

        # Simulate power loss before committing new data.
        print(f"Power loss during write of Record {record_id}")
        print("Previous committed data preserved")

        return False

    def corrupt_record(self, record_id):
        if record_id not in self.records:
            print("Corruption simulation failed: Record not found")
            return False

        self.records[record_id].simulate_corruption()

        print(f"Record {record_id} data corrupted for testing")
        return True

    def display_all_records(self):
        print("\nNVM STORAGE SUMMARY")
        print("------------------------------")

        for record_id, record in self.records.items():
            status = "VALID" if record.is_valid() else "CORRUPTED"

            print(
                f"Record ID: {record_id} | "
                f"Writes: {record.write_count} | "
                f"Integrity: {status}"
            )

        print("------------------------------")


if __name__ == "__main__":

    nvm = NvmManager()

    nvm.write_record(101, [10, 20, 30])
    nvm.write_record(102, [40, 50, 60])
    nvm.write_record(103, [70, 80, 90])

    nvm.read_record(101)

    nvm.write_record(101, [15, 25, 35])

    nvm.simulate_interrupted_write(
        101, [100, 110, 120]
    )

    nvm.read_record(101)

    nvm.corrupt_record(102)

    nvm.read_record(102)

    nvm.display_all_records()