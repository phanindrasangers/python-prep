import csv
import os

# CSV 04. Keep only some rows and count them by a column.
# HOW IT WORKS: an "if" picks the rows we want. A dict counts how many rows each env has.
# The sample data is in samples/servers.csv.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "servers.csv")


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def not_running(rows):
    result = []
    for row in rows:
        if row["status"] != "running":
            result.append(row)
    return result


def count_by(rows, column):
    counts = {}
    for row in rows:
        value = row[column]
        if value in counts:
            counts[value] = counts[value] + 1
        else:
            counts[value] = 1
    return counts


def main():
    rows = read_rows(SAMPLE_FILE)
    problems = not_running(rows)
    for row in problems:
        print("not running:", row["name"], row["status"])
    env_counts = count_by(rows, "env")
    print("rows per env:", env_counts)
    ok = [r["name"] for r in problems] == ["web-2", "cache-1"] and env_counts == {"prod": 2, "dev": 2}
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
