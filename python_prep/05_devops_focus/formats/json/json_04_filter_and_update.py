import json
import os

# JSON 04. Filter a list, change a value, and turn one item back into a JSON string.
# HOW IT WORKS: we change the data in memory only. The sample file is never written.
# json.dumps() turns a Python dict into a JSON string (the text form).
# The sample data is in samples/servers.json.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "servers.json")


def read_json(path):
    with open(path) as f:
        return json.load(f)


def running_names(servers):
    names = []
    for server in servers:
        if server["status"] == "running":
            names.append(server["name"])
    return names


def mark_running(servers, name):
    for server in servers:
        if server["name"] == name:
            server["status"] = "running"
    return servers


def main():
    servers = read_json(SAMPLE_FILE)
    before = running_names(servers)
    servers = mark_running(servers, "web-2")
    after = running_names(servers)
    text = json.dumps(servers[1])
    print("before:", before)
    print("after:", after)
    print("as text:", text)
    ok = before == ["web-1", "db-1"] and after == ["web-1", "web-2", "db-1"] and '"running"' in text
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
