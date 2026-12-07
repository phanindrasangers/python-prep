# Q45. Check the health of an HTTP endpoint.
# HOW IT WORKS: request the URL. If it answers 200, it is healthy.
# An error code (500, 404...) raises HTTPError, so we return that code.
# If the server cannot be reached at all, we return "unreachable".
# The test starts a small local web server, so it runs without internet.

import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200 if self.path == "/ok" else 500
        self.send_response(code)
        self.end_headers()
        self.wfile.write(b"hello")

    def log_message(self, format, *args):
        pass                                           # keep the output quiet


def check_health(url):
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except urllib.error.URLError:
        return "unreachable"


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    healthy = check_health(base + "/ok")
    broken = check_health(base + "/bad")
    down = check_health("http://127.0.0.1:1/")         # nothing listens on port 1

    server.shutdown()
    server.server_close()

    print("healthy:", healthy, "| broken:", broken, "| down:", down)
    print("PASS" if (healthy, broken, down) == (200, 500, "unreachable") else "FAIL")


if __name__ == "__main__":
    main()
