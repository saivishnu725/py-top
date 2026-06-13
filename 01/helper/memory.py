# Memory Usage:     6.1 GB / 15.5 GB

from pathlib import Path

def kB_to_GiB(bytes):
    return bytes / 1024 / 1024

def parse_mem():
    content = Path('/proc/meminfo').read_text()
    lines = content.splitlines()
    total = avail = 0
    for line in lines:
        # if "MemTotal" in line:
        if line.startswith("MemTotal"):
            total = int(line.split()[1])
        # elif "MemAvailable" in line:
        elif line.startswith("MemAvailable"):
            avail = int(line.split()[1])
        if total and avail:
            break
    total = kB_to_GiB(total)
    avail = kB_to_GiB(avail)
    # print(f"Total: {total:.2f}GB")
    # print(f"Available: {avail:.2f}GB")
    used = total - avail
    # print(f"Used: {used:.2f}GB")

    print(f"Memory Usage: {used:.2f} GiB / {total:.2f} GiB")

# python memory.py
# Memory Usage: 5.55 GB / 8.05 GB
