import os
# Q2. Print all lines from a log file.
# HOW IT WORKS: loop over the file and print each line. Strip the newline so
# the output does not have extra blank lines.
# The sample data is in samples/q02.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q02.log")


def print_all_lines(path):
    count = 0
    with open(path) as f:
        for line in f:
            print(line.rstrip("\n"))
            count += 1
    return count


def main():
    printed = print_all_lines(SAMPLE_FILE)
    print("PASS" if printed == 6 else "FAIL")


if __name__ == "__main__":
    main()
