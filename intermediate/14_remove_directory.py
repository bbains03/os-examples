import os 

directory = "practice_output/empty"

os.makedirs(directory, exist_ok=True)
os.rmdir(directory)

file_path = "practice_output/empty"

file_exists = os.path.exists(file_path)

print(file_exists)
