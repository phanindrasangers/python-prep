import os
# Q12. Find the line numbers of all errors, and for each error, the NEXT error line.
# HOW IT WORKS: first collect all error line numbers. Then pair each one with the
# one after it. The last error has no next error, so it gets None.
# The sample data is in samples/q12.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q12.log")


def error_line_numbers(path):
    numbers = []
    with open(path) as f:
        for line_number, line in enumerate(f, start=1):
            if "error" in line.lower():
                numbers.append(line_number)
    return numbers


def next_error_pairs(numbers):
    pairs = []
    for i, current in enumerate(numbers):
        next_one = numbers[i + 1] if i + 1 < len(numbers) else None
        pairs.append((current, next_one))
    return pairs


def main():
    numbers = error_line_numbers(SAMPLE_FILE)
    pairs = next_error_pairs(numbers)
    for current, next_one in pairs:
        print(f"Error on line {current}, next error on line {next_one}")
    print("PASS" if pairs == [(2, 5), (5, 6), (6, None)] else "FAIL")


if __name__ == "__main__":
    main()
