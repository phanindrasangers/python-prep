# Q25. Count the running and stopped servers.
# HOW IT WORKS: start a dictionary with a count of 0 for each status we care about.
# Then go through the servers and add 1 to the matching status.
# The sample data is in samples/q25.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q25.json")


def count_by_status(data):
    counts = {"running": 0, "stopped": 0}
    for server in data["servers"]:
        status = server["status"]
        if status in counts:
            counts[status] += 1
    return counts


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    counts = count_by_status(data)
    print(f"Running: {counts['running']}, Stopped: {counts['stopped']}")
    print("PASS" if counts == {"running": 2, "stopped": 1} else "FAIL")


if __name__ == "__main__":
    main()
