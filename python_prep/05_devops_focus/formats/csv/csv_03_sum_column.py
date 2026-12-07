import csv
import os

# CSV 03. Add up a number column.
# HOW IT WORKS: CSV values are strings, so we use int() before adding.
# The sample data is in samples/servers.csv.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "servers.csv")


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def total(rows, column):
    total_value = 0
    for row in rows:
        total_value = total_value + int(row[column])
    return total_value


def main():
    rows = read_rows(SAMPLE_FILE)
    total_cpu = total(rows, "cpu")
    total_memory = total(rows, "memory")
    print("total cpu:", total_cpu)
    print("total memory (MB):", total_memory)
    ok = total_cpu == 9 and total_memory == 18432
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
