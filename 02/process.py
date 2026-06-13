import os

# dir_list = os.walk("/proc/") # gives all subdir recursively
dir_list = next(os.walk("/proc"))[1] # [1] gives only the immediate subdir

# print([d for d in dir_list if d.isdigit() ]) # print d in dir_list if it is a digit
process = list()
for d in dir_list:
    if d.isdigit():
        try:
            with open(f"/proc/{d}/status") as f:
                s1 = f.readlines()
                name = "unknown"
                mem = 0
                for lines in s1:
                    if lines.startswith("Name"):
                        name = lines.split()[1]
                    elif lines.startswith("VmRSS"):
                        # print(f"{d}\t{lines.split()[1]}")
                        process.append({"pid": d,
                                        "mem": int(lines.split()[1]),
                                        "name": name
                                        })
        except FileNotFoundError:
            continue

# print(process)

print(f"PID\tMEM(kb)\t\tName")
# for i in process:
#     print(i)

process_sorted = sorted(process, key=lambda item: item['mem'], reverse=True)
idx = 0
for i in process_sorted:
    print(f"{i['pid']}\t{i['mem']}\t\t{i['name']}")
    idx = idx + 1
    if idx == 5:
        break

# python process.py
# PID     Name            MEM
# 21148   845932          code
# 6848    768948          firefox
# 19846   670556          code
# 13666   633200          Isolated
# 35439   587684          Isolated
