# Q34. Find the largest and second-largest numbers in a list.
# HOW IT WORKS: keep two variables, "largest" and "second". Go through the numbers:
#   - a number bigger than largest moves the old largest down to second.
#   - a number between second and largest becomes the new second.
# Duplicates of the largest are skipped, so "second" is a different value.

def largest_and_second(numbers):
    largest = None
    second = None
    for n in numbers:
        if largest is None or n > largest:
            if largest is not None and n != largest:
                second = largest
            largest = n
        elif n != largest and (second is None or n > second):
            second = n
    return largest, second


def main():
    largest, second = largest_and_second([10, 5, 20, 20, 8])
    print("Largest:", largest, "Second largest:", second)
    print("PASS" if (largest, second) == (20, 10) else "FAIL")


if __name__ == "__main__":
    main()
