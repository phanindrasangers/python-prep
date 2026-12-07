import os

import yaml  # PyYAML package: pip install pyyaml

# YAML 02. Read nested values (a list of containers inside a deployment).
# HOW IT WORKS: the containers are a LIST, so we loop over them and read each dict.
# The sample data is in samples/deployment.yaml.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "deployment.yaml")


def read_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def container_images(data):
    images = {}
    containers = data["spec"]["template"]["spec"]["containers"]
    for container in containers:
        images[container["name"]] = container["image"]
    return images


def main():
    data = read_yaml(SAMPLE_FILE)
    images = container_images(data)
    print("images:", images)
    ok = images == {"app": "payments:2.4.1", "sidecar": "envoy:1.30"}
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
