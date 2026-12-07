# Q36. Remove duplicates from a list.
# HOW IT WORKS: go through the list in order. Keep an item only if we have not seen it.
# This keeps the first occurrence and the original order. A plain set() would lose the order.

def remove_duplicates(items):
    seen = set()
    unique = []
    for item in items:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


def main():
    result = remove_duplicates([3, 1, 3, 2, 1])
    print(result)
    print("PASS" if result == [3, 1, 2] else "FAIL")


if __name__ == "__main__":
    main()
