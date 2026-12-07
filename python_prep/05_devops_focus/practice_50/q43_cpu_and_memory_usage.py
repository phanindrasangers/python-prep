# Q43. Monitor CPU and memory utilization.
# HOW IT WORKS:
#   - Memory: /proc/meminfo lists values in kB. Used = MemTotal - MemAvailable.
#   - CPU: os.getloadavg() gives the "load average" (how busy the CPUs are, last 1 minute).
#     Load is an approximation of CPU use. For an exact % you would read /proc/stat
#     twice and compare the numbers (mention this in an interview).
# Linux only.

import os


def read_meminfo():
    values = {}
    with open("/proc/meminfo") as f:
        for line in f:
            key, rest = line.split(":", 1)
            values[key] = int(rest.split()[0])         # first number is in kB
    return values


def check_cpu_and_memory():
    load_1min = os.getloadavg()[0]
    mem = read_meminfo()
    used_percent = (mem["MemTotal"] - mem["MemAvailable"]) * 100 / mem["MemTotal"]
    return round(load_1min, 2), round(used_percent, 1)


def main():
    load, mem_percent = check_cpu_and_memory()
    print(f"Load average (1 min): {load}")
    print(f"Memory used: {mem_percent}%")
    print("PASS" if load >= 0 and 0 <= mem_percent <= 100 else "FAIL")


if __name__ == "__main__":
    main()
