# Q15. Extract all IPv4 addresses from the text using re.findall().
# HOW IT WORKS: the pattern describes the SHAPE of an IPv4 address:
#   1-3 digits, a dot, three times, then 1-3 digits.
# \b means "word boundary", so we do not match in the middle of a longer number.
# NOTE: the pattern only checks the shape. "999.1.1.1" still matches (Q16 checks validity).
# The sample data is in samples/q15.log.

import os
import re

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q15.log")

IPV4_PATTERN = r"\b\d{1,3}(?:\.\d{1,3}){3}\b"


def extract_ipv4(text):
    return re.findall(IPV4_PATTERN, text)


def main():
    text = open(SAMPLE_FILE).read()
    found = extract_ipv4(text)
    print(found)
    print("PASS" if len(found) == 4 and found[1] == "10.0.0.5" else "FAIL")


if __name__ == "__main__":
    main()
