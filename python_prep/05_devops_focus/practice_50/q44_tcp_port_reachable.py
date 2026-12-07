# Q44. Check whether a TCP port is reachable.
# HOW IT WORKS: try to open a TCP connection to host:port with a short timeout.
# If it connects, the port is reachable. If it fails (refused, timeout), it is not.
# The test opens a real local listener, so it runs without internet.

import socket


def is_port_reachable(host, port, timeout=2):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True
    except OSError:
        return False


def main():
    # Open a listening port on this machine (port 0 = let the system pick a free port)
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", 0))
    server.listen()
    port = server.getsockname()[1]

    open_result = is_port_reachable("127.0.0.1", port)
    server.close()
    closed_result = is_port_reachable("127.0.0.1", port)   # nothing listens now

    print(f"Port {port} open? {open_result}")
    print(f"Port {port} after closing? {closed_result}")
    print("PASS" if open_result is True and closed_result is False else "FAIL")


if __name__ == "__main__":
    main()
