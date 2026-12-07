import os
# Q4. Count how many lines contain ERROR.
# HOW IT WORKS: for each line, check if the text "ERROR" is inside it.
# This check is case-sensitive, so the lowercase "error" line is not counted.
# The sample data is in samples/q04.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q04.log")


def count_error_lines(path):
    count = 0
    with open(path) as f:
        for line in f:
            if "ERROR" in line:
                count += 1
    return count


def main():
    total = count_error_lines(SAMPLE_FILE)
    print("Lines with ERROR:", total)
    print("PASS" if total == 2 else "FAIL")


if __name__ == "__main__":
    main()
