import os

with os.scandir("beginner") as entries:
    for entry in entries:
        if entry.is_file():
            print(entry.name)