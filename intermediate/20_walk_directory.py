import os

for root, directories, files in os.walk("beginner"):
    print(root)
    print(directories)
    print(files)