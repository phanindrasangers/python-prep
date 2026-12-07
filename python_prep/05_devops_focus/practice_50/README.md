# Python Coding Questions: DevOps / SRE (50 questions, one file each)

Run any file with `python3 q01_read_log_line_by_line.py`. Each file ends with `PASS` or `FAIL`.
Sample input is kept in separate files in the `samples/` folder, one file per program (for example `samples/q01.log` for Q1 and `samples/q21.json` for Q21). The programs read their own file, so the data is never written inside the code.
Questions that only use short values (Q16, Q31-Q38, Q40) keep their values in the code, and Q44, Q45, Q49 and Q50 create their data while they run.

## 1. File handling and log parsing (Q1-Q13)
- [q01](q01_read_log_line_by_line.py) read a log line by line
- [q02](q02_print_all_lines.py) print all lines
- [q03](q03_count_total_lines.py) count total lines
- [q04](q04_count_error_lines.py) count lines with ERROR
- [q05](q05_print_only_error_lines.py) print only ERROR lines
- [q06](q06_find_word_in_log.py) find a specific word
- [q07](q07_error_lines_with_numbers.py) ERROR lines with line numbers
- [q08](q08_enumerate_lines.py) lines with indexes using enumerate()
- [q09](q09_count_error_occurrences.py) count ERROR occurrences (not lines)
- [q10](q10_count_levels_separately.py) count INFO, WARNING, ERROR separately
- [q11](q11_case_insensitive_error_match.py) case-insensitive error matching
- [q12](q12_next_error_occurrences.py) next ERROR occurrence for each error
- [q13](q13_most_frequent_log_level.py) most frequent log level

## 2. String manipulation and regular expressions (Q14-Q20)
- [q14](q14_extract_ip_addresses.py) extract IP addresses
- [q15](q15_extract_ipv4_with_findall.py) extract IPv4 with `re.findall()`
- [q16](q16_validate_ip_address.py) validate an IP with `ipaddress`
- [q17](q17_nginx_status_codes.py) HTTP status codes from Nginx logs
- [q18](q18_extract_timestamps.py) timestamps from log lines
- [q19](q19_find_word_with_regex.py) all occurrences of a word using regex
- [q20](q20_lines_error_or_warning.py) lines with ERROR or WARNING

## 3. JSON parsing (Q21-Q30)
- [q21](q21_read_json_with_load.py) read JSON with `json.load()`
- [q22](q22_print_specific_fields.py) print specific fields
- [q23](q23_extract_server_names.py) extract server names
- [q24](q24_filter_servers_by_status.py) filter servers by status
- [q25](q25_count_running_and_stopped.py) count running and stopped servers
- [q26](q26_parse_kubernetes_pods.py) parse Kubernetes pod info
- [q27](q27_print_only_running_pods.py) print only Running pods
- [q28](q28_count_not_running_pods.py) count pods that are not Running
- [q29](q29_dict_to_json_with_dumps.py) dictionary to JSON with `json.dumps()`
- [q30](q30_handle_invalid_json.py) handle invalid JSON

## 4. Python fundamentals (Q31-Q40)
- [q31](q31_reverse_string_no_slicing.py) reverse a string without slicing
- [q32](q32_palindrome_check.py) palindrome check
- [q33](q33_find_duplicate_elements.py) find duplicates
- [q34](q34_largest_and_second_largest.py) largest and second-largest
- [q35](q35_character_frequency.py) character frequency
- [q36](q36_remove_duplicates_from_list.py) remove duplicates, keep order
- [q37](q37_common_elements.py) common elements of two lists
- [q38](q38_sort_dict_by_values.py) sort a dictionary by values
- [q39](q39_word_frequency_in_file.py) word frequency in a text file
- [q40](q40_find_missing_numbers.py) missing numbers in a sequence

## 5. DevOps / SRE automation (Q41-Q50)
- [q41](q41_check_process_running.py) is a Linux process running (reads `/proc`)
- [q42](q42_disk_usage_alert.py) disk usage alert above 80%
- [q43](q43_cpu_and_memory_usage.py) CPU load and memory usage
- [q44](q44_tcp_port_reachable.py) is a TCP port reachable
- [q45](q45_http_endpoint_health.py) HTTP endpoint health
- [q46](q46_parse_k8s_pod_status.py) pod status and restarts from JSON
- [q47](q47_find_crashloopbackoff_pods.py) pods in CrashLoopBackOff
- [q48](q48_failed_pods_from_command_output.py) failed pods from `kubectl` text output
- [q49](q49_cleanup_old_files.py) delete files by age (dry run first)
- [q50](q50_monitor_multiple_urls.py) monitor multiple URLs

Modules used: mostly `os`, `json` and `time`. The other modules are kept only where the question is about them: `re` (Q15, Q19 are regex questions), `ipaddress` (Q16), `socket` (Q44), and `urllib`, `threading` and `http.server` (Q45, Q50 need a small local web server to test).

Q41, Q43 and Q42 read Linux system files. Q44, Q45 and Q50 use a local test server, so nothing leaves your machine.
