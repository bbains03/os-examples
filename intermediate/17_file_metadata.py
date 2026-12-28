import os

metadata = os.stat("README.md")

print(metadata.st_size)
print(metadata.st_mtime)

