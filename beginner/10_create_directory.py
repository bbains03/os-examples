import os 

os.makedirs("practice_output/beginner", exist_ok=True)

directory_exists = os.path.isdir("practice_output/beginner")
print(directory_exists)

