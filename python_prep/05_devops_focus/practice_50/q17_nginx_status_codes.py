import os

# Q17. Extract the HTTP status codes from Nginx logs.
# HOW IT WORKS: in the Nginx format, the request is inside double quotes, and the
# status code comes right after the closing quote:
#     "GET /home HTTP/1.1" 200 512
# Splitting the line on the quote character gives 3 pieces. The 3rd piece is
# " 200 512", and its first word is the status code.
# The sample data is in samples/q17.log.

SAMPLE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples", "q17.log")


def extract_status_codes(text):
    codes = []
    for line in text.splitlines():
        pieces = line.split('"')                 # cut the line at each quote mark
        if len(pieces) >= 3:
            words_after_request = pieces[2].split()
            if len(words_after_request) > 0:
                codes.append(words_after_request[0])
    return codes


def main():
    codes = extract_status_codes(open(SAMPLE_FILE).read())
    print("Status codes:", codes)
    print("PASS" if codes == ["200", "500", "404", "200"] else "FAIL")


if __name__ == "__main__":
    main()
