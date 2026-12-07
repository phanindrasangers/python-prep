# Q29. Convert a Python dictionary into JSON text using json.dumps().
# HOW IT WORKS: json.dumps(data) returns a string of JSON. indent=2 makes it
# easy to read. (json.dump, without the "s", writes straight to a file.)
# The sample data is in samples/q29.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q29.json")


def to_json_text(data):
    return json.dumps(data, indent=2)


def main():
    data = json.loads(open(SAMPLE_FILE).read())       # start from a dictionary
    text = to_json_text(data)
    print(text)
    # check: going back from JSON text must give the same dictionary
    ok = json.loads(text) == data
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
