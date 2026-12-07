# Q23. Extract the server names from JSON.
# HOW IT WORKS: loop over the list of servers and keep only the "name" field.
# A list comprehension does the same in one line: [s["name"] for s in servers]
# The sample data is in samples/q23.json.

import os
import json

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q23.json")


def extract_server_names(data):
    names = []
    for server in data["servers"]:
        names.append(server["name"])
    return names


def main():
    data = json.loads(open(SAMPLE_FILE).read())
    names = extract_server_names(data)
    print("Server names:", names)
    print("PASS" if names == ["web-1", "web-2", "db-1"] else "FAIL")


if __name__ == "__main__":
    main()
