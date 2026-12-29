import os

counts = {}

for filename in os.listdir("beginner"):
    name, extension = os.path.splitext(filename)
    counts[extension] = counts.get(extension, 0) + 1

print(counts)

