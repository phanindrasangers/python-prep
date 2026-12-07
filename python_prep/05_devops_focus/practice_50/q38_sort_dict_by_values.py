# Q38. Sort a dictionary by its VALUES.
# HOW IT WORKS: d.items() gives (key, value) pairs. sorted() with key=lambda pair: pair[1]
# sorts the pairs by the value (the second item). Dictionaries keep order in Python 3.7+,
# so we can also rebuild a dictionary from the sorted pairs.

def sort_by_value(data):
    pairs = sorted(data.items(), key=lambda pair: pair[1])
    return dict(pairs)


def main():
    result = sort_by_value({"a": 3, "b": 1, "c": 2})
    print(result)
    ok = list(result.items()) == [("b", 1), ("c", 2), ("a", 3)]
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
