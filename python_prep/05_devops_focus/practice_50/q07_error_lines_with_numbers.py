import os
# Q7. Print the ERROR lines together with their line numbers.
# HOW IT WORKS: count lines with a number that starts at 1, and keep (number, line)
# pairs where the line contains ERROR.
# The sample data is in samples/q07.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q07.log")


def error_lines_with_numbers(path):
    result = []
    line_number = 0
    with open(path) as f:
        for line in f:
            line_number += 1
            if "ERROR" in line:
                result.append((line_number, line.rstrip("\n")))
    return result


def main():
    rows = error_lines_with_numbers(SAMPLE_FILE)
    for number, line in rows:
        print(f"Line {number}: {line}")
    print("PASS" if [n for n, _ in rows] == [2, 6] else "FAIL")


if __name__ == "__main__":
    main()
