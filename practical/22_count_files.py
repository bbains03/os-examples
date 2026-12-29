import os 

count = 0


for root, directories, files in os.walk("beginner"):
    for filename in files:
        if filename.endswith(".py"):
            count += 1

total = count

print(total)

