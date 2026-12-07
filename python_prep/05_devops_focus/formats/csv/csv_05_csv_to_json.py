import csv
import json
import os

# CSV 05. Convert a CSV file to a JSON file.
# HOW IT WORKS: read each row as a dict (csv), then write the list of dicts as JSON (json).
# The output file is created next to this script and deleted at the end.
# The sample data is in samples/servers.csv.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "servers.csv")
OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "csv_05_output.json")


def read_rows(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def main():
    rows = read_rows(SAMPLE_FILE)
    try:
        with open(OUTPUT_FILE, "w") as f:
            json.dump(rows, f, indent=2)
        with open(OUTPUT_FILE) as f:
            back = json.load(f)
        print("first item:", back[0])
        ok = len(back) == 4 and back[0]["name"] == "web-1"
        print("PASS" if ok else "FAIL")
    finally:
        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)


if __name__ == "__main__":
    main()
