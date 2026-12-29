import os 

cpu_count = os.cpu_count()

cur_pid = os.getpid()

os_fam = os.name

print(f"CPU count: {cpu_count}")
print(f"Process ID: {cur_pid}")
print(f"Operating System: {os.name}")

