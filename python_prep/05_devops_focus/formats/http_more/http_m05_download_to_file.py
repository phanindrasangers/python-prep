import os
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

# HTTP M05. Download a response and save it to a file.
# HOW IT WORKS: read the response as bytes (resp.read()), write the bytes to a file in "wb" mode,
# then compare with the original sample file. The downloaded file is deleted at the end.
# The server sends samples/status.json and the download is saved next to this script.

HERE = os.path.dirname(os.path.abspath(__file__))
STATUS_FILE = os.path.join(HERE, "samples", "status.json")
DOWNLOAD_FILE = os.path.join(HERE, "http_m05_downloaded.json")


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


def download(url, path):
    with urllib.request.urlopen(url, timeout=5) as resp:
        body = resp.read()
    with open(path, "wb") as f:
        f.write(body)
    return len(body)


def main():
    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}/status"
        size = download(url, DOWNLOAD_FILE)
        with open(DOWNLOAD_FILE, "rb") as f:
            saved = f.read()
        with open(STATUS_FILE, "rb") as f:
            original = f.read()
        print("saved bytes:", size)
        ok = saved == original and size > 0
        print("PASS" if ok else "FAIL")
    finally:
        server.shutdown()
        server.server_close()
        if os.path.exists(DOWNLOAD_FILE):
            os.remove(DOWNLOAD_FILE)


if __name__ == "__main__":
    main()
