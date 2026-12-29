import os

for root, directories, files in os.walk("beginner"):
    for filename in files:
        if filename.endswith(".py"):
            joined_path = os.path.join(root, filename)
            print(joined_path)
