import os

# Q18. Extract the timestamps from log lines.
# HOW IT WORKS: in Nginx/Apache logs the time is inside square brackets:
#     [06/Dec/2026:10:00:01 +0000]
# 1. Find the position of "[" and "]" in the line.
# 2. Take the text between them.
# 3. Keep the part before the space (the +0000 timezone is dropped).
# The sample data is in samples/q18.log.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q18.log")


def extract_timestamps(text):
    stamps = []
    for line in text.splitlines():
        start = line.find("[")
        end = line.find("]")
        if start != -1 and end > start:
            inside = line[start + 1:end]          # "06/Dec/2026:10:00:01 +0000"
            stamps.append(inside.split(" ")[0])   # "06/Dec/2026:10:00:01"
    return stamps


def main():
    stamps = extract_timestamps(open(SAMPLE_FILE).read())
    for stamp in stamps:
        print(stamp)
    ok = len(stamps) == 4 and stamps[0] == "06/Dec/2026:10:00:01"
    print("PASS" if ok else "FAIL")


if __name__ == "__main__":
    main()
