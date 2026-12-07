import os
# Q11. Find error lines no matter the case: ERROR, Error, error.
# HOW IT WORKS: lower() turns the whole line into lowercase first,
# so the check "error" in line.lower() matches every spelling.
# The sample data is in samples/q11.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q11.log")


def case_insensitive_errors(path):
    matches = []
    with open(path) as f:
        for line_number, line in enumerate(f, start=1):
            if "error" in line.lower():
                matches.append(line_number)
    return matches


def main():
    line_numbers = case_insensitive_errors(SAMPLE_FILE)
    print("Error lines:", line_numbers)
    print("PASS" if line_numbers == [2, 5, 6, 7] else "FAIL")


if __name__ == "__main__":
    main()
