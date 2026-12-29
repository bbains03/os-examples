import os

count = 0
total_size = 0
largest_size = -1
largest_path = None

for root, directories, files in os.walk("beginner"):
    for filename in files:
        if filename.endswith(".py"):
            count += 1
            file_path = os.path.join(root, filename)
            file_size = os.path.getsize(file_path)
            total_size += file_size 
            
            if file_size > largest_size:
                largest_size = file_size
                largest_path = file_path

print(f"Directory: beginner")
print(f"Python files: {count}")
print(f"Total size: {total_size} bytes")
print(f"Largest file: {largest_path}")
print(f"Largest file size: {largest_size} bytes")
