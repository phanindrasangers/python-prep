import os 

FILE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),"app.log")

print(FILE_PATH)

def count_log_lines(file_path):

    count = 0 

    with open(file_path) as file:
        for i  in file:
            count += 1
    return count 

def print_lines(file_path):

    lines = []
    with open(file_path) as file:
        for i in file:
            lines.append(i.strip())
        return lines

def print_error_occurence(file_path):

    count = 0 

    with open(file_path) as file: 
        for i in file:
            if "ERROR" in i.upper():
                count += 1
        return count 

def print_only_error_lines(file_path):

    with open(file_path) as file:

        error_lines = []

        for i in file:
            if "ERROR" in i.upper():
                error_lines.append(i.strip())
        return error_lines
    
def filter_custom_word_line(file_path,word):

    custom_word_line = []

    with open(file_path) as file:
        for i in file:
            if word.upper() in i.upper():
                custom_word_line.append(i.strip())
        return custom_word_line



def count_levels(file_path):

    log_count = { 
        "INFO": 0,
        "ERROR": 0,
        "WARNING": 0
    }

    with open(file_path) as file: 
        for line in file:
            line = line.upper()
            for level in log_count:
                log_count[level] += line.count(level)

    for level,count in log_count.items():
        print(f"{level}: {count}")



def most_frequent_log_level(file_path):

    log_count = { 
        "INFO": 0,
        "ERROR": 0,
        "WARNING": 0
    }

    with open(file_path) as file:
        for line in file:
            line = line.upper()
            for level in log_count:
                log_count[level] += line.count(level)
    most_frequent = max ( log_count, key=log_count.get)

    return most_frequent, log_count[most_frequent]


def main():

    line_count = count_log_lines(FILE_PATH)
    print(f"line_count: {line_count}")
    all_lines = print_lines(FILE_PATH)
    print(f"all-log-lines: {all_lines}")
    error_occurence = print_error_occurence(FILE_PATH)
    print(f"occurence of error word: {error_occurence}")
    error_lines_only = print_only_error_lines(FILE_PATH)
    print(f"Error lines : {error_lines_only}")
    custom_word_line = filter_custom_word_line(FILE_PATH,"Database")
    print(f"custom word line: {custom_word_line}")
    print(count_levels(FILE_PATH))

    level, count = most_frequent_log_level(FILE_PATH)
    print(f"most-frequent-log-level: {level}")
    print(f"Count: {count}")



if __name__ == "__main__":
    main()