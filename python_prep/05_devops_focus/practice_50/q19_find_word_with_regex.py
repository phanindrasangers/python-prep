# Q19. Find all occurrences of a particular word using a regex.
# HOW IT WORKS: \bGET\b matches the word GET only as a whole word.
# So "GETTING" would NOT match, but "GET" would. re.finditer() gives each match
# with its position in the text.
# The sample data is in samples/q19.log.

import os
import re

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q19.log")

WORD = "GET"


def find_word_positions(text, word):
    pattern = r"\b" + re.escape(word) + r"\b"
    return [m.start() for m in re.finditer(pattern, text)]


def main():
    positions = find_word_positions(open(SAMPLE_FILE).read(), WORD)
    print(f"'{WORD}' found {len(positions)} times at positions {positions}")
    print("PASS" if len(positions) == 3 else "FAIL")


if __name__ == "__main__":
    main()
