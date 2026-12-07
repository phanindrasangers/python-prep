import os
# Q5. Print only the ERROR lines.
# HOW IT WORKS: loop over the lines, keep the ones that contain "ERROR", print them.
# The sample data is in samples/q05.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q05.log")


def get_error_lines(path):
    errors = []
    with open(path) as f:
        for line in f:
            if "ERROR" in line:
                errors.append(line.rstrip("\n"))
    return errors


def main():
    errors = get_error_lines(SAMPLE_FILE)
    for line in errors:
        print(line)
    print("PASS" if len(errors) == 2 and all("ERROR" in e for e in errors) else "FAIL")


if __name__ == "__main__":
    main()
