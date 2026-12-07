import os

# Q39. Count the word frequency in a text file.
# HOW IT WORKS: read the file, lowercase it so "The" and "the" are the same word,
# split it into words, and add 1 to each word's count in a dictionary.
# The sample data is in samples/q39.txt.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q39.txt")


def word_frequency(path):
    counts = {}
    with open(path) as f:
        for line in f:
            for word in line.lower().split():
                word = word.strip(".,!?")
                if word in counts:
                    counts[word] = counts[word] + 1
                else:
                    counts[word] = 1
    return counts


def main():
    counts = word_frequency(SAMPLE_FILE)
    print(counts)
    ok = counts["the"] == 4 and counts["dog"] == 2 and counts["saw"] == 2 and counts["cat"] == 1
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
