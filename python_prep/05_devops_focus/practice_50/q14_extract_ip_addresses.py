import os
# Q14. Extract the IP addresses from a log file.
# In this log format the client IP is the FIRST word of each line.
# The sample data is in samples/q14.log.


SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q14.log")


def extract_ips(path):
    ips = []
    with open(path) as f:
        for line in f:
            words = line.split()
            if words:
                ips.append(words[0])
    return ips


def main():
    ips = extract_ips(SAMPLE_FILE)
    print(ips)
    print("PASS" if ips == ["192.168.1.10", "10.0.0.5", "192.168.1.10", "999.1.1.1"] else "FAIL")


if __name__ == "__main__":
    main()
