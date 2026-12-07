# Q30. Handle invalid JSON using exception handling.
# HOW IT WORKS: json.loads() raises json.JSONDecodeError when the text is broken.
# Wrap the call in try/except so the script reports the problem instead of crashing.
# The sample data is in samples/q30_good.json and samples/q30_bad.json.

import os
import json

GOOD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q30_good.json")
BAD_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q30_bad.json")


def parse_json_text(text):
    try:
        return json.loads(text), None
    except json.JSONDecodeError as error:
        return None, f"Invalid JSON: {error.msg} at position {error.pos}"


def main():
    good_data, good_error = parse_json_text(open(GOOD_FILE).read())
    bad_data, bad_error = parse_json_text(open(BAD_FILE).read())   # missing closing brace

    print("Good input ->", good_data, good_error)
    print("Bad input  ->", bad_data, bad_error)

    ok = good_data == {"name": "web-1"} and bad_data is None and bad_error is not None
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
