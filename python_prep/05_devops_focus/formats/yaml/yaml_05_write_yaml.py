import os

import yaml  # PyYAML package: pip install pyyaml

# YAML 05. Write a dict to a YAML file with yaml.safe_dump(), then read it back.
# HOW IT WORKS: sort_keys=False keeps the keys in the order we wrote them.
# The output file is created next to this script and deleted at the end.

OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "yaml_05_output.yaml")


def write_yaml(path, data):
    with open(path, "w") as f:
        yaml.safe_dump(data, f, sort_keys=False)


def read_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def main():
    data = {"name": "web-3", "env": "prod", "ports": [80, 443], "enabled": True}
    try:
        write_yaml(OUTPUT_FILE, data)
        back = read_yaml(OUTPUT_FILE)
        print("read back:", back)
        ok = back == data
        print("PASS" if ok else "FAIL")
    finally:
        if os.path.exists(OUTPUT_FILE):
            os.remove(OUTPUT_FILE)


if __name__ == "__main__":
    main()
