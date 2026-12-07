import json
import os

import yaml  # PyYAML package: pip install pyyaml

# YAML 04. Convert YAML to JSON text.
# HOW IT WORKS: safe_load() gives plain dicts and lists, and json.dumps() writes them as JSON text.
# We load the JSON text again and check it matches the YAML data.
# The sample data is in samples/deployment.yaml.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "deployment.yaml")


def read_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def main():
    data = read_yaml(SAMPLE_FILE)
    text = json.dumps(data, indent=2)
    print(text[:80] + "...")
    ok = json.loads(text) == data
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
