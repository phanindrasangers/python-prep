# Q31. Reverse a string WITHOUT using slicing (no [::-1]).
# HOW IT WORKS: start with an empty string. For each character, put it at the FRONT.
#   "abc" -> "a" -> "ba" -> "cba"

def reverse_string(text):
    result = ""
    for ch in text:
        result = ch + result
    return result


def main():
    tests = {"hello": "olleh", "a": "a", "": "", "DevOps": "spOveD"}
    ok = True
    for text, expected in tests.items():
        got = reverse_string(text)
        print(f"{text!r} -> {got!r}")
        if got != expected:
            ok = False
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
