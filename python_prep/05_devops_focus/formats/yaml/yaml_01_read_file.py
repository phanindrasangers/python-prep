import os

import yaml  # PyYAML package. It is NOT in the standard library: pip install pyyaml

# YAML 01. Read a YAML file with yaml.safe_load().
# HOW IT WORKS: YAML uses indentation instead of brackets. safe_load() turns it into dicts and lists.
# Always use safe_load (not load) when the file is not trusted.
# The sample data is in samples/deployment.yaml.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "deployment.yaml")


def read_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def main():
    data = read_yaml(SAMPLE_FILE)
    print("kind:", data["kind"])
    print("name:", data["metadata"]["name"])
    print("replicas:", data["spec"]["replicas"])
    ok = data["kind"] == "Deployment" and data["spec"]["replicas"] == 3
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
