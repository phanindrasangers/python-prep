import os
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

# HTTP M03. Tell apart 200, 404, 500 and "server is down".
# HOW IT WORKS: urlopen() returns normally for 2xx codes. For 4xx and 5xx it raises HTTPError,
# which still has the code in e.code. If the server cannot be reached at all, it raises URLError.
# No sample file is needed here: the status codes are the whole test.

CODES = {"/ok": 200, "/missing": 404, "/boom": 500}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code = CODES.get(self.path, 404)
        self.send_response(code)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, format, *args):
        pass  # keep the terminal quiet


def check(url):
    try:
        with urllib.request.urlopen(url, timeout=5) as resp:
            return resp.status
    except urllib.error.HTTPError as e:
        return e.code
    except urllib.error.URLError as e:
        return f"unreachable: {e.reason}"


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    port = server.server_address[1]
    base = f"http://127.0.0.1:{port}"
    try:
        ok_result = check(base + "/ok")
        missing_result = check(base + "/missing")
        boom_result = check(base + "/boom")
    finally:
        server.shutdown()
        server.server_close()

    # The server is stopped now, so this port is closed and the check must fail to connect.
    down_result = check(base + "/ok")

    print("/ok ->", ok_result)
    print("/missing ->", missing_result)
    print("/boom ->", boom_result)
    print("stopped server ->", down_result)
    ok = (
        ok_result == 200
        and missing_result == 404
        and boom_result == 500
        and str(down_result).startswith("unreachable")
    )
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
