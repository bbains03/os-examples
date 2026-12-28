import os

original_directory = os.getcwd()

os.chdir("beginner")
print(os.getcwd())

os.chdir(original_directory)
print(os.getcwd())
