# CLI tool similar to top.
## Features:

1. CPU usage
2. RAM usage
3. Disk usage
4. Network usage
5. Process listing

```python
# sample output
            SYSTEM MONITOR

CPU Usage:        23.5%
Memory Usage:     6.1 GB / 15.5 GB
Disk Usage:       420 GB / 931 GB

Network:
    RX: 120 MB
    TX: 45 MB

Top Processes:
PID     CPU%    MEM%    NAME
1234    15.2    2.1     firefox
5678    10.4    1.3     code
9012    7.1     0.8     docker

```

```py
# clear screen
print("\033[H\033[J", end="")
```