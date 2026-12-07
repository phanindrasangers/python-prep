import os
# Q3. Count the total number of lines in a log file.
# HOW IT WORKS: start a counter at 0, add 1 for each line in the loop.
# The sample data is in samples/q03.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q03.log")


def count_lines(path):
    count = 0
    with open(path) as f:
        for _ in f:
            count += 1
    return count


def main():
    total = count_lines(SAMPLE_FILE)
    print("Total lines:", total)
    print("PASS" if total == 6 else "FAIL")


if __name__ == "__main__":
    main()
