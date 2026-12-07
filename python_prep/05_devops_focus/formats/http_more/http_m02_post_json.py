import json
import os
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

# HTTP M02. Send JSON with POST and read the answer.
# HOW IT WORKS: the client sends a JSON body with method="POST" and a Content-Type header.
# The server reads the body (Content-Length tells it how many bytes), adds an "id", and replies with 201 (Created).
# The payload is in samples/new_server.json.

HERE = os.path.dirname(os.path.abspath(__file__))
PAYLOAD_FILE = os.path.join(HERE, "samples", "new_server.json")


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/servers":
            length = int(self.headers["Content-Length"])
            received = json.loads(self.rfile.read(length).decode("utf-8"))
            received["id"] = 42
            body = json.dumps(received).encode("utf-8")
            self.send_response(201)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def post_json(url, payload):
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url, data=body, method="POST", headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=5) as resp:
        return resp.status, json.loads(resp.read().decode("utf-8"))


def main():
    with open(PAYLOAD_FILE) as f:
        payload = json.load(f)
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/servers"
        status, reply = post_json(url, payload)
        print("status code:", status)
        print("server replied:", reply)
        ok = status == 201 and reply["id"] == 42 and reply["name"] == "web-3"
        print("PASS" if ok else "FAIL")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
