# CPU Usage:        23.5%

import time

def parse_cpu_token(token):
    # cpu  64856    409     11201   2852684 2377    2154    1106
    # -     0       1       2       3       4       5       6
    # cpu   user   nice    system  idle    iowait  irq     softirq

    values = list(map(float, token.split()[1:]))
    # total = user + nice + system + idle + iowait + irq + softirq
    total = sum(values)
    # idle = idle + iowait
    idle = values[3] + values[4]
    return (total, idle)

def parse_cpu():
    with open("/proc/stat") as f:
        s1 = f.readline()

    time.sleep(1)

    with open("/proc/stat") as f:
        s2 = f.readline()

    total1, idle1 = parse_cpu_token(s1)
    total2, idle2 = parse_cpu_token(s2)

    # load average 1sec: (deltaTotal - deltaIdle) / deltaTotal * 100
    delta_total = total2 - total1
    delta_idle = idle2 - idle1
    usage = (delta_total - delta_idle) / delta_total * 100
    print(f"CPU Usage: {usage:.3f}%")

# python cpu.py
# CPU Usage: 2.671%
