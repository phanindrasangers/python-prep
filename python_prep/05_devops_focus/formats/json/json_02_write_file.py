import json
import os

# JSON 02. Write Python data to a JSON file with json.dump(), then read it back.
# HOW IT WORKS: json.dump(data, f, indent=2) writes readable JSON.
# We read it back and compare. The output file is created next to this script and deleted at the end.

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "json_02_output.json")


def write_json(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)


def read_json(path):
    with open(path) as f:
        return json.load(f)


def main():
    data = {"service": "api", "replicas": 3, "ports": [80, 443]}
    try:
        write_json(OUTPUT_FILE, data)
        back = read_json(OUTPUT_FILE)
        print("read back:", back)
        ok = back == data
        print("PASS" if ok else "FAIL")
    finally:
        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)


if __name__ == "__main__":
    main()
