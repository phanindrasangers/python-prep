# Q16. Check whether a string is a valid IP address, using the ipaddress module.
# HOW IT WORKS: ipaddress.ip_address() raises ValueError if the text is not a valid IP.
# So we try it, and return True if it works and False if it raises an error.
# This is stricter than a regex: "999.1.1.1" is rejected because 999 is over 255.

import ipaddress


def is_valid_ip(text):
    try:
        ipaddress.ip_address(text)
        return True
    except ValueError:
        return False


def main():
    tests = {
        "10.0.0.5": True,
        "999.1.1.1": False,
        "192.168.1": False,
        "::1": True,
        "hello": False,
    }
    results_ok = True
    for text, expected in tests.items():
        got = is_valid_ip(text)
        print(f"{text:12} valid? {got}")
        if got != expected:
            results_ok = False
    print("PASS" if results_ok else "FAIL")


if __name__ == "__main__":
    main()
