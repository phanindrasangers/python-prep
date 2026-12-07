# Q47. Identify the Kubernetes pods in CrashLoopBackOff.
# HOW IT WORKS: CrashLoopBackOff is a WAITING reason inside a container's state:
#     state -> waiting -> reason = "CrashLoopBackOff"
# Use .get() with a default {} so a missing key does not crash the script.
# The sample data is in samples/q47.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q47.json")


def crashloop_pods(data):
    names = []
    for item in data["items"]:
        for container in item["status"].get("containerStatuses", []):
            waiting = container.get("state", {}).get("waiting", {})
            if waiting.get("reason") == "CrashLoopBackOff":
                names.append(item["metadata"]["name"])
                break                                    # one match per pod is enough
    return names


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    names = crashloop_pods(data)
    print("Pods in CrashLoopBackOff:", names)
    print("PASS" if names == ["worker-5c2"] else "FAIL")


if __name__ == "__main__":
    main()
