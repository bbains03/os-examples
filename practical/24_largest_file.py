import os

largest_size = -1
largest_path = None

for root, directories, files in os.walk("beginner"):
    for filename in files:
        if filename.endswith(".py"):
            file_path = os.path.join(root, filename)
            file_size = os.path.getsize(file_path)

            if file_size > largest_size:
                largest_size = file_size
                largest_path = file_path

print(largest_path)
print(largest_size)