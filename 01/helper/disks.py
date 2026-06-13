# Disk Usage:       420 GB / 931 GB

import shutil

def B_to_GiB(bytes):
    return bytes / (1024 ** 3)

def parse_disks():
    # usage(total=113319403520, used=38680842240, free=68834934784)
    usage = shutil.disk_usage("/")
    # [113319403520, 38680952832, 68834824192]
    values = list(usage)
    # print(f"Total: {B_to_GiB(values[0]):.2f} GiB")
    # print(f"Used: {B_to_GiB(values[1]):.2f} GiB")
    # print(f"Free: {B_to_GiB(values[2]):.2f} GiB")
    print(f"Disk Usage: {B_to_GiB(values[1]):.2f} GiB / {B_to_GiB(values[0]):.2f} GiB")

# python disks.py
# Disk Usage: 64.11 GiB / 105.54 GiB
