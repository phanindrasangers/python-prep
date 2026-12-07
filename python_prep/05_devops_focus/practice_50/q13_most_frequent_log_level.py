import os

# Q13. Find the most frequently occurring log level.
# HOW IT WORKS: count each level in a plain dictionary (same idea as Q10),
# then go through the dictionary and keep the level with the biggest count.
# The sample data is in samples/q13.log.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q13.log")


def count_levels(path):
    counts = {}
    with open(path) as f:
        for line in f:
            words = line.split()
            if len(words) >= 3:
                level = words[2].upper()
                if level in counts:
                    counts[level] = counts[level] + 1
                else:
                    counts[level] = 1
    return counts


def most_frequent_level(path):
    counts = count_levels(path)
    best_level = None
    best_count = 0
    for level in counts:
        if counts[level] > best_count:
            best_level = level
            best_count = counts[level]
    return best_level, best_count


def main():
    level, count = most_frequent_level(SAMPLE_FILE)
    print(f"Most frequent level: {level} ({count} times)")
    print("PASS" if (level, count) == ("ERROR", 3) else "FAIL")


if __name__ == "__main__":
    main()
