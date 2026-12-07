import json
import os

# JSON 05. Handle a broken JSON file without crashing.
# HOW IT WORKS: json.load() raises json.JSONDecodeError when the text is not valid JSON.
# We catch it and print where the problem is (e.lineno and e.colno).
# The sample data is in samples/broken.json (it has a trailing comma, which JSON does not allow).

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "broken.json")


def read_json_safely(path):
    try:
        with open(path) as f:
            return json.load(f), None
    except json.JSONDecodeError as e:
        return None, f"bad JSON at line {e.lineno}, column {e.colno}: {e.msg}"


def main():
    data, error = read_json_safely(SAMPLE_FILE)
    print("data:", data)
    print("error:", error)
    ok = data is None and error is not None and "line 1" in error
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
