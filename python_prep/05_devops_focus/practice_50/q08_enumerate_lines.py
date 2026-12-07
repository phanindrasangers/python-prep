import os
# Q8. Print all lines with their index, using enumerate().
# HOW IT WORKS: enumerate(file, start=1) gives (index, line) pairs for each line.
# The sample data is in samples/q08.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q08.log")


def lines_with_index(path):
    rows = []
    with open(path) as f:
        for index, line in enumerate(f, start=1):
            rows.append((index, line.rstrip("\n")))
    return rows


def main():
    rows = lines_with_index(SAMPLE_FILE)
    for index, line in rows:
        print(f"{index}: {line}")
    print("PASS" if [i for i, _ in rows] == [1, 2, 3, 4, 5, 6] else "FAIL")


if __name__ == "__main__":
    main()
