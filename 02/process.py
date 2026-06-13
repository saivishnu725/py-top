import os

# dir_list = os.walk("/proc/") # gives all subdir recursively
dir_list = next(os.walk("/proc"))[1] # [1] gives only the immediate subdir

# print([d for d in dir_list if d.isdigit() ]) # print d in dir_list if it is a digit
process = dict()
for d in dir_list:
    if d.isdigit():
        try:
            with open(f"/proc/{d}/status") as f:
                s1 = f.readlines()
                for lines in s1:
                    if lines.startswith("VmRSS"):
                        # print(f"{d}\t{lines.split()[1]}")
                        process[d] = int(lines.split()[1])
        except FileNotFoundError:
            continue

# print(process)

print("PID\tMEM")
# for pid, mem in process.items():
#     print(f"{pid}\t{mem}")

process_sorted = {k: v for k, v in sorted(process.items(), key=lambda item: item[1], reverse=True)}
idx = 0
for pid,  mem in process_sorted.items():
    print(f"{pid}\t{mem}")
    idx = idx + 1
    if idx == 5:
        break

#  python process.py
# PID     MEM
# 21148   898524
# 6848    745636
# 13666   631764
# 19846   590436
# 35439   581944
