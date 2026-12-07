import json
import os
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

# HTTP M01. Call a REST endpoint with GET and read the JSON answer.
# HOW IT WORKS: we start a tiny local server (no internet needed). It sends samples/status.json.
# urllib.request.urlopen() does the GET. json.loads() turns the response text into a dict.
# Port 0 means "pick any free port", so this never clashes with another program.

HERE = os.path.dirname(os.path.abspath(__file__))
STATUS_FILE = os.path.join(HERE, "samples", "status.json")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/status":
            with open(STATUS_FILE, "rb") as f:
                body = f.read()
            self.send_response(200)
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


def get_json(url):
    with urllib.request.urlopen(url, timeout=5) as resp:
        content_type = resp.headers["Content-Type"]
        data = json.loads(resp.read().decode("utf-8"))
        return resp.status, content_type, data


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/status"
        status, content_type, data = get_json(url)
        print("status code:", status)
        print("content type:", content_type)
        print("data:", data)
        ok = status == 200 and "json" in content_type and data["status"] == "ok"
        print("PASS" if ok else "FAIL")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
