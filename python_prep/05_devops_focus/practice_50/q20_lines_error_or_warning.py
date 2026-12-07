import os

# Q20. Find lines that contain either ERROR or WARNING.
# HOW IT WORKS: check each line twice with "in": does it have ERROR? does it have WARNING?
# If either check is True, keep the line.
# The sample data is in samples/q20.log.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q20.log")


def lines_with_error_or_warning(path):
    matches = []
    with open(path) as f:
        for line in f:
            if "ERROR" in line or "WARNING" in line:
                matches.append(line.rstrip("\n"))
    return matches


def main():
    matches = lines_with_error_or_warning(SAMPLE_FILE)
    for line in matches:
        print(line)
    print("PASS" if len(matches) == 3 else "FAIL")


if __name__ == "__main__":
    main()
