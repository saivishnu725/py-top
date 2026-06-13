from helper.cpu import parse_cpu
from helper.memory import parse_mem
from helper.disks import parse_disks

parse_cpu()
parse_mem()
parse_disks()

# python top.py
# CPU Usage: 2.333%
# Memory Usage: 5.63 GiB / 7.68 GiB
# Disk Usage: 36.03 GiB / 105.54 GiB
