# Q42. Check disk usage and alert when it is above 80%.
# HOW IT WORKS: os.statvfs(path) gives the size of the disk in "blocks".
#   total = all blocks, used = total blocks minus free blocks.
#   percent = used * 100 / total. If percent is above the threshold, alert is True.
# (os.statvfs works on Linux and Mac.)

import os


def check_disk(path, threshold):
    info = os.statvfs(path)
    total = info.f_blocks * info.f_frsize
    used = (info.f_blocks - info.f_bfree) * info.f_frsize
    percent = used * 100 / total
    return round(percent, 1), percent > threshold


def main():
    percent, alert = check_disk("/", 80)
    print(f"Disk used: {percent}%  ALERT: {alert}")

    # Two sanity checks: a threshold of 0 must always alert, 100 must never alert.
    always_alert = check_disk("/", 0)[1]
    never_alert = check_disk("/", 100)[1]
    ok = 0 < percent <= 100 and always_alert and not never_alert
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
