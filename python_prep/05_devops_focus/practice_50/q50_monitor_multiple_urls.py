# Q50. Write a script that monitors multiple URLs.
# HOW IT WORKS:
#   1. Keep a list of URLs.
#   2. Check each one (same idea as Q45) and store its result in a dictionary.
#   3. Print a report and mark anything that is not 200 as a problem.
# The test starts a small local web server, so it runs without internet.

import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code = 200 if self.path in ("/home", "/cart") else 404
        self.send_response(code)
        self.end_headers()

    def log_message(self, format, *args):
        pass


def check_health(url):
    try:
        with urllib.request.urlopen(url, timeout=3) as response:
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except urllib.error.URLError:
        return "unreachable"


def monitor(urls):
    report = {}
    for url in urls:                                     # step 2
        report[url] = check_health(url)
    return report


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    urls = [base + "/home", base + "/cart", base + "/missing", "http://127.0.0.1:1/"]
    report = monitor(urls)

    server.shutdown()
    server.server_close()

    for url, status in report.items():                   # step 3
        flag = "OK" if status == 200 else "PROBLEM"
        print(f"{flag:8} {status}  {url}")

    expected = [200, 200, 404, "unreachable"]
    ok = [report[u] for u in urls] == expected
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
