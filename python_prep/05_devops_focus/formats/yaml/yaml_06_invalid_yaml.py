import os

import yaml  # PyYAML package: pip install pyyaml

# YAML 06. Handle a broken YAML file without crashing.
# HOW IT WORKS: safe_load() raises yaml.YAMLError when the file is not valid YAML.
# We catch it and print the first line of the message.
# The sample data is in samples/broken.yaml (its indentation is wrong and a list is never closed).

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "broken.yaml")


def read_yaml_safely(path):
    try:
        with open(path) as f:
            return yaml.safe_load(f), None
    except yaml.YAMLError as e:
        return None, str(e).splitlines()[0]


def main():
    data, error = read_yaml_safely(SAMPLE_FILE)
    print("data:", data)
    print("error:", error)
    ok = data is None and error is not None
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
