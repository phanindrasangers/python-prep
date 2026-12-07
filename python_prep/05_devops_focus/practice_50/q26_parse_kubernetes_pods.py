# Q26. Parse Kubernetes pod information from JSON.
# HOW IT WORKS: `kubectl get pods -o json` returns a dictionary with an "items" list.
# Each pod has its name in metadata.name, its namespace in metadata.namespace,
# and its phase (Running, Pending, Failed...) in status.phase.
# The sample data is in samples/q26.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q26.json")


def parse_pods(data):
    pods = []
    for item in data["items"]:
        pods.append((item["metadata"]["namespace"],
                     item["metadata"]["name"],
                     item["status"]["phase"]))
    return pods


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    pods = parse_pods(data)
    for namespace, name, phase in pods:
        print(f"{namespace:6} {name:12} {phase}")
    expected = [("prod", "api-7d9f", "Running"),
                ("prod", "worker-5c2", "Pending"),
                ("dev", "batch-1a", "Failed")]
    print("PASS" if pods == expected else "FAIL")


if __name__ == "__main__":
    main()
