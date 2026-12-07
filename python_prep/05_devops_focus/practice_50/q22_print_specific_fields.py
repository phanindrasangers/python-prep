# Q22. Read JSON data and print specific fields.
# HOW IT WORKS: after loading, a dictionary is read with data["key"].
# For a list inside, loop over it and read each item's fields.
# The sample data is in samples/q22.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q22.json")


def print_name_and_ip(data):
    rows = []
    for server in data["servers"]:
        rows.append((server["name"], server["ip"]))
    return rows


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    rows = print_name_and_ip(data)
    for name, ip in rows:
        print(f"{name} -> {ip}")
    expected = [("web-1", "10.0.0.1"), ("web-2", "10.0.0.2"), ("db-1", "10.0.0.3")]
    print("PASS" if rows == expected else "FAIL")


if __name__ == "__main__":
    main()
