import os

total_size = 0

for root, directories, files in os.walk("beginner"):
    for filename in files:
        if filename.endswith(".py"):
            file_path = os.path.join(root, filename)
            file_size = os.path.getsize(file_path)
            total_size += file_size

print(total_size)

