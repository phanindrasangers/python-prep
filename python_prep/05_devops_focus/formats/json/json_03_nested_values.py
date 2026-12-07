import json
import os

# JSON 03. Read nested values safely.
# HOW IT WORKS: data["spec"]["containers"] goes one level deeper each time.
# .get("key", default) returns the default when the key is missing, instead of crashing.
# The sample data is in samples/deployment.json.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "deployment.json")


def read_json(path):
    with open(path) as f:
        return json.load(f)


def get_image(deployment, container_name):
    for container in deployment["spec"]["containers"]:
        if container["name"] == container_name:
            return container.get("image", "unknown")
    return None


def main():
    deployment = read_json(SAMPLE_FILE)
    app_image = get_image(deployment, "app")
    missing = get_image(deployment, "nope")
    sidecar_port = deployment["spec"]["containers"][1].get("port", 80)  # sidecar has no port
    print("app image:", app_image)
    print("missing container:", missing)
    print("sidecar port:", sidecar_port)
    ok = app_image == "payments:2.4.1" and missing is None and sidecar_port == 80
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
