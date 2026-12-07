import json
import os

# JSON 01. Read a JSON file with json.load().
# HOW IT WORKS: open the file, then json.load() turns the text into Python lists and dicts.
# The sample data is in samples/servers.json.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "servers.json")


def read_servers(path):
    with open(path) as f:
        return json.load(f)


def main():
    servers = read_servers(SAMPLE_FILE)
    print("count:", len(servers))
    for server in servers:
        print(server["name"], server["status"])
    ok = isinstance(servers, list) and len(servers) == 3 and servers[0]["name"] == "web-1"
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
