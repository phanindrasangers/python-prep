import os
import threading
import time
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

# HTTP M04. Send a header, read a header, and stop waiting after a timeout.
# HOW IT WORKS:
#   - We send "X-Request-Id" with the request. The server copies it back in "X-Echo-Id".
#   - "/slow" waits 1 second before answering. Our client only waits 0.3 seconds, so it gives up.
# Headers are key/value pairs sent with the request (like a label on a parcel).

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/echo":
            request_id = self.headers.get("X-Request-Id", "none")
            self.send_response(200)
            self.send_header("X-Echo-Id", request_id)
            self.send_header("Content-Length", "0")
            self.end_headers()
        elif self.path == "/slow":
            time.sleep(1)
            try:
                self.send_response(200)
                self.send_header("Content-Length", "0")
                self.end_headers()
            except (BrokenPipeError, ConnectionResetError):
                pass  # the client already gave up, so nobody is listening
        else:
            self.send_response(404)
            self.send_header("Content-Length", "0")
            self.end_headers()

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def get_with_header(url):
    req = urllib.request.Request(url, headers={"X-Request-Id": "abc-123"})
    with urllib.request.urlopen(req, timeout=5) as resp:
        return resp.headers["X-Echo-Id"]


def get_with_timeout(url, seconds):
    try:
        with urllib.request.urlopen(url, timeout=seconds) as resp:
            return f"status {resp.status}"
    except OSError as e:  # URLError and TimeoutError are both kinds of OSError
        return f"error: {type(e).__name__}"


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        echoed = get_with_header(base + "/echo")
        slow_result = get_with_timeout(base + "/slow", 0.3)
    finally:
        server.shutdown()
        server.server_close()

    print("echoed id:", echoed)
    print("slow endpoint with 0.3s timeout:", slow_result)
    ok = echoed == "abc-123" and slow_result.startswith("error")
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
