# Q46. Parse Kubernetes pod status from JSON.
# HOW IT WORKS: each pod has a phase (Running, Pending...) and a list of
# containerStatuses. Each container has a restartCount. We add the restarts of all
# containers in the pod to get one number per pod.
# The sample data is in samples/q46.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q46.json")


def parse_pod_status(data):
    pods = []
    for item in data["items"]:
        status = item["status"]
        restarts = 0
        for container in status.get("containerStatuses", []):
            restarts += container["restartCount"]
        pods.append({
            "name": item["metadata"]["name"],
            "namespace": item["metadata"]["namespace"],
            "phase": status["phase"],
            "restarts": restarts,
        })
    return pods


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    pods = parse_pod_status(data)
    for pod in pods:
        print(f"{pod['namespace']}/{pod['name']}: {pod['phase']}, restarts={pod['restarts']}")
    ok = pods[1]["restarts"] == 7 and pods[0]["restarts"] == 0 and pods[2]["phase"] == "Failed"
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
