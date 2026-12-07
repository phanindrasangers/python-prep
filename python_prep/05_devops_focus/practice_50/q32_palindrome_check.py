# Q32. Check whether a string is a palindrome (reads the same forwards and backwards).
# HOW IT WORKS (two pointers): one pointer starts at the left end, one at the right end.
# Compare them, then move them towards the middle. Any mismatch means "not a palindrome".

def is_palindrome(text):
    left = 0
    right = len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


def main():
    tests = {"racecar": True, "hello": False, "a": True, "abba": True, "abc": False}
    ok = True
    for text, expected in tests.items():
        got = is_palindrome(text)
        print(f"{text:8} palindrome? {got}")
        if got != expected:
            ok = False
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
