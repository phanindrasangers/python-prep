import csv
import os

# CSV 01. Read a CSV file with csv.DictReader.
# HOW IT WORKS: the first line is the header (the column names). Each other line becomes a dict,
# so row["name"] gives the value in the "name" column. Every value is a STRING, even numbers.
# The sample data is in samples/servers.csv.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "servers.csv")


def read_rows(path):
    rows = []
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            rows.append(row)
    return rows


def main():
    rows = read_rows(SAMPLE_FILE)
    for row in rows:
        print(row["name"], row["env"], row["status"])
    ok = len(rows) == 4 and rows[0]["name"] == "web-1" and rows[0]["cpu"] == "2"
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
