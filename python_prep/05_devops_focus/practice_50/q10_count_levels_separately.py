import os
# Q10. Count INFO, WARNING and ERROR occurrences separately.
# HOW IT WORKS: the level is the 3rd word of each line. Convert it to uppercase
# so "error" and "ERROR" count together, then add 1 to that level's count.
# The sample data is in samples/q10.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q10.log")


def count_levels(path):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    with open(path) as f:
        for line in f:
            words = line.split()
            if len(words) < 3:
                continue
            level = words[2].upper()
            if level in counts:
                counts[level] += 1
    return counts


def main():
    counts = count_levels(SAMPLE_FILE)
    print(counts)
    print("PASS" if counts == {"INFO": 2, "WARNING": 1, "ERROR": 3} else "FAIL")


if __name__ == "__main__":
    main()
