import os
# Q6. Find a specific word in a log file.
# HOW IT WORKS: loop over the lines and keep the ones where the word appears.
# The word check is "in", so "Database" is found anywhere on the line.
# The sample data is in samples/q06.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q06.log")


def find_word(path, word):
    matches = []
    with open(path) as f:
        for line in f:
            if word in line:
                matches.append(line.rstrip("\n"))
    return matches


def main():
    matches = find_word(SAMPLE_FILE, "Database")
    for line in matches:
        print("Found:", line)
    if not matches:
        print("Word not found")
    print("PASS" if len(matches) == 2 else "FAIL")


if __name__ == "__main__":
    main()
