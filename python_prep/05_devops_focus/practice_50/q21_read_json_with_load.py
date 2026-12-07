# Q21. Read a JSON file using json.load().
# HOW IT WORKS: json.load(file) reads the whole file and turns it into a Python
# dictionary or list. (json.loads, with an "s", is for text you already have in a string.)
# The sample data is in samples/q21.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q21.json")


def read_json_file(path):
    with open(path) as f:
        return json.load(f)


def main():
    data = read_json_file(SAMPLE_FILE)
    print("Loaded type:", type(data).__name__, "| servers:", len(data["servers"]))
    print("PASS" if isinstance(data, dict) and len(data["servers"]) == 3 else "FAIL")


if __name__ == "__main__":
    main()
