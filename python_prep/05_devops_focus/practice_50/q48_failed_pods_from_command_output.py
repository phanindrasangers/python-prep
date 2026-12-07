import os
# Q48. Find the failed pods from the text output of a command.
# HOW IT WORKS: `kubectl get pods` prints a table. The first line is the header.
# Each row has columns: NAME, READY, STATUS, RESTARTS, AGE.
# Split each row into words. STATUS is word 2. Anything other than Running or
# Completed is a problem.
# The sample data is in samples/q48.txt.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q48.txt")

HEALTHY_STATUSES = ("Running", "Completed")


def failed_pods(output):
    failed = []
    lines = output.strip().splitlines()[1:]              # skip the header line
    for line in lines:
        parts = line.split()
        name, status = parts[0], parts[2]
        if status not in HEALTHY_STATUSES:
            failed.append((name, status))
    return failed


def main():
    result = failed_pods(open(SAMPLE_FILE).read())
    for name, status in result:
        print(f"{name}: {status}")
    expected = [("worker-5c2", "CrashLoopBackOff"), ("batch-1a", "Error")]
    print("PASS" if result == expected else "FAIL")


if __name__ == "__main__":
    main()
