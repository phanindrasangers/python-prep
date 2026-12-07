# Q27. Print only the pods that are in the Running state.
# HOW IT WORKS: same as Q26, but keep a pod only when status.phase is "Running".
# The sample data is in samples/q27.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q27.json")


def running_pods(data):
    result = []
    for item in data["items"]:
        if item["status"]["phase"] == "Running":
            result.append((item["metadata"]["namespace"], item["metadata"]["name"]))
    return result


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    pods = running_pods(data)
    for namespace, name in pods:
        print(f"Running: {namespace}/{name}")
    print("PASS" if pods == [("prod", "api-7d9f")] else "FAIL")


if __name__ == "__main__":
    main()
