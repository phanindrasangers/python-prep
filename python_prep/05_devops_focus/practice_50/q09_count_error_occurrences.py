import os
# Q9. Count the occurrences of ERROR in a log file.
# Difference from Q4: Q4 counts LINES. Q9 counts how many times the word appears.
# A line can contain ERROR twice, so str.count() is used to count inside each line.
# The sample data is in samples/q09.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q09.log")


def count_error_occurrences(path):
    total = 0
    with open(path) as f:
        for line in f:
            total += line.count("ERROR")
    return total


def main():
    total = count_error_occurrences(SAMPLE_FILE)
    print("ERROR occurrences:", total)
    print("PASS" if total == 3 else "FAIL")


if __name__ == "__main__":
    main()
