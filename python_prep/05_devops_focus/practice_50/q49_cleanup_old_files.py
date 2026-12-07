# Q49. Automate file cleanup based on file age.
# HOW IT WORKS:
#   1. The cutoff time is "now minus N days".
#   2. A file is OLD if its modification time (mtime) is earlier than the cutoff.
#   3. Always do a dry run first (print what WOULD be deleted). Only delete when told to.
# The test makes its own small folder next to this file, and removes it at the end.

import os
import time


def find_old_files(folder, days):
    cutoff = time.time() - days * 86400                  # 86400 seconds in a day
    old = []
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if os.path.isfile(path) and os.path.getmtime(path) < cutoff:
            old.append(path)
    return old


def cleanup_old_files(folder, days, dry_run=True):
    old = find_old_files(folder, days)
    if dry_run:
        print("DRY RUN - would delete:", [os.path.basename(p) for p in old])
    else:
        for path in old:
            os.remove(path)
    return old


def main():
    folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "q49_test_folder")
    os.makedirs(folder, exist_ok=True)
    old_path = os.path.join(folder, "old.log")
    new_path = os.path.join(folder, "new.log")
    try:
        for path in (old_path, new_path):
            with open(path, "w") as f:
                f.write("data")
        ten_days_ago = time.time() - 10 * 86400
        os.utime(old_path, (ten_days_ago, ten_days_ago))  # make old.log look 10 days old

        preview = cleanup_old_files(folder, 7, dry_run=True)
        still_there = os.path.exists(old_path)

        cleanup_old_files(folder, 7, dry_run=False)
        deleted = not os.path.exists(old_path)
        kept = os.path.exists(new_path)

        ok = (len(preview) == 1 and still_there and deleted and kept)
        print("PASS" if ok else "FAIL")
    finally:
        for path in (old_path, new_path):
            if os.path.exists(path):
                os.remove(path)
        os.rmdir(folder)


if __name__ == "__main__":
    main()
