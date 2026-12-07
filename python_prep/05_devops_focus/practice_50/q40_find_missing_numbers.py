# Q40. Find the missing numbers in a sequence.
# HOW IT WORKS: build the full range we expect (from the smallest to the largest number),
# then remove the numbers we have. What is left is missing.
# A set makes the "is it present?" check fast.

def find_missing(numbers):
    low = min(numbers)
    high = max(numbers)
    present = set(numbers)
    missing = []
    for n in range(low, high + 1):
        if n not in present:
            missing.append(n)
    return missing


def main():
    result = find_missing([1, 2, 4, 6, 7])
    print("Missing:", result)
    print("PASS" if result == [3, 5] else "FAIL")


if __name__ == "__main__":
    main()
