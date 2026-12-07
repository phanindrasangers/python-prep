# Q41. Check whether a Linux process is running.
# HOW IT WORKS: on Linux, every running process has a folder /proc/<PID>.
# The file /proc/<PID>/comm holds the process name. Look through all PID folders
# and compare the names. (Linux only. On Mac, the same idea uses `pgrep`.)

import os


def is_process_running(name):
    for pid in os.listdir("/proc"):
        if not pid.isdigit():
            continue                                   # skip non-process entries
        try:
            with open(f"/proc/{pid}/comm") as f:
                if f.read().strip() == name:
                    return True
        except OSError:
            continue                                   # process ended while we looked
    return False


def main():
    # Our own process is running, so its name must be found.
    my_name = open("/proc/self/comm").read().strip()
    found_mine = is_process_running(my_name)
    found_fake = is_process_running("no-such-process-xyz")
    print(f"'{my_name}' running? {found_mine}")
    print(f"'no-such-process-xyz' running? {found_fake}")
    print("PASS" if found_mine and not found_fake else "FAIL")


if __name__ == "__main__":
    main()
