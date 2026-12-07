# Q37. Find the elements that two lists have in common.
# HOW IT WORKS: put the second list in a set (fast lookups). Then keep each item of
# the first list that is in that set, and skip repeats.

def common_elements(first, second):
    lookup = set(second)
    common = []
    for item in first:
        if item in lookup and item not in common:
            common.append(item)
    return common


def main():
    result = common_elements([1, 2, 3, 4], [3, 4, 5])
    print("Common:", result)
    print("PASS" if result == [3, 4] else "FAIL")


if __name__ == "__main__":
    main()
