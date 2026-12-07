# Q24. Filter the servers based on their status.
# HOW IT WORKS: keep only the servers whose "status" equals the value we want.
# Here we want "running" servers.
# The sample data is in samples/q24.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q24.json")


def filter_by_status(data, wanted):
    result = []
    for server in data["servers"]:
        if server["status"] == wanted:
            result.append(server)
    return result


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    running = filter_by_status(data, "running")
    for server in running:
        print(server["name"], server["ip"])
    names = [s["name"] for s in running]
    print("PASS" if names == ["web-1", "db-1"] else "FAIL")


if __name__ == "__main__":
    main()
