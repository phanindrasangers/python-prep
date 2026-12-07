
import os
import re
import ipaddress

SAMPLE_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "ip.log"
)


def is_valid_ip(text):
    try:
        ipaddress.IPv4Address(text)
        return True
    except ValueError:
        return False


def extract_ips(file_path):
    ips = []

    with open(file_path) as file:
        for line in file:
            words = line.split()

            if words:
                ips.append(words[0])

    return ips


def extract_ipv4(text):
    ipv4_pattern = r"\b\d{1,3}(?:\.\d{1,3}){3}\b"
    return re.findall(ipv4_pattern, text)


def extract_valid_ipv4(file_path):

    with open(file_path) as file:
        text = file.read()

    found = extract_ipv4(text)

    valid_ips = []

    for ip in found:
        if is_valid_ip(ip):
            valid_ips.append(ip)

    return valid_ips


def main():

    listed_ips = extract_ips(SAMPLE_FILE)
    print("First-word IPs:", listed_ips)

    with open(SAMPLE_FILE) as file:
        text = file.read()

    found = extract_ipv4(text)
    print("Extracted IPs:", found)

    valid_ips = extract_valid_ipv4(SAMPLE_FILE)
    print("Valid IPv4 addresses:", valid_ips)


if __name__ == "__main__":
    main()
