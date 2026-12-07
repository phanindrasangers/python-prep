import csv
import os

# CSV 02. Write rows to a CSV file with csv.DictWriter, then read them back.
# HOW IT WORKS: writeheader() writes the column names once, writerows() writes each dict as one line.
# newline="" stops Windows from adding blank lines. The output file is deleted at the end.

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "csv_02_output.csv")
FIELDS = ["name", "env", "status"]


def write_rows(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    rows = [
        {"name": "api-1", "env": "prod", "status": "running"},
        {"name": "api-2", "env": "dev", "status": "stopped"},
    ]
    try:
        write_rows(OUTPUT_FILE, rows)
        back = read_rows(OUTPUT_FILE)
        print("read back:", back)
        ok = back == rows
        print("PASS" if ok else "FAIL")
    finally:
        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)


if __name__ == "__main__":
    main()
