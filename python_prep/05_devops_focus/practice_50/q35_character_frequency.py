# Q35. Count the frequency of each character in a string.
# HOW IT WORKS: a dictionary maps each character to how many times it appeared.
# For each character, add 1 to its count (start at 0 if it is new).

def char_frequency(text):
    freq = {}
    for ch in text:
        freq[ch] = freq.get(ch, 0) + 1
    return freq


def main():
    result = char_frequency("banana")
    print(result)
    print("PASS" if result == {"b": 1, "a": 3, "n": 2} else "FAIL")


if __name__ == "__main__":
    main()
