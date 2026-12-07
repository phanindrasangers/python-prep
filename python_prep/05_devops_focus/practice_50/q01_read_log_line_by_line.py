import os
# Q1. Read a log file line by line.
# HOW IT WORKS: open the file, then loop over it. Python gives one line per loop step.
# The sample data is in samples/q01.log (not inside this code).


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q01.log")


def read_lines(path):
    lines = []
    with open(path) as f:
        for line in f:                       # one line at a time
            lines.append(line.rstrip("\n"))
    return lines


def main():
    lines = read_lines(SAMPLE_FILE)
    print("Lines read:", len(lines))
    print("PASS" if len(lines) == 6 else "FAIL")


if __name__ == "__main__":
    main()



