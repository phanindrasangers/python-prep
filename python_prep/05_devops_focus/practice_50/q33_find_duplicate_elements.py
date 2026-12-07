# Q33. Find the duplicate elements in a list.
# HOW IT WORKS: keep a set of numbers we have SEEN. If a number is already in
# "seen", it is a duplicate. Store duplicates in a set too, so each is listed once.

def find_duplicates(items):
    seen = set()
    duplicates = set()
    for item in items:
        if item in seen:
            duplicates.add(item)
        else:
            seen.add(item)
    return sorted(duplicates)


def main():
    result = find_duplicates([1, 2, 2, 3, 3, 3, 4])
    print("Duplicates:", result)
    print("PASS" if result == [2, 3] else "FAIL")


if __name__ == "__main__":
    main()
