# Q28. Count the pods that are NOT Running.
# HOW IT WORKS: loop over the pods, and add 1 whenever the phase is not "Running".
# The sample data is in samples/q28.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q28.json")


def count_not_running(data):
    count = 0
    for item in data["items"]:
        if item["status"]["phase"] != "Running":
            count += 1
    return count


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    total = count_not_running(data)
    print("Pods not Running:", total)
    print("PASS" if total == 2 else "FAIL")


if __name__ == "__main__":
    main()
