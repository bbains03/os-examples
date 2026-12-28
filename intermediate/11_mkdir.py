import os 

os.makedirs("practice_output", exist_ok=True)

if not os.path.exists("practice_output/single"):
    os.mkdir("practice_output/single")

directory_exists = os.path.isdir("practice_output/single")

print(directory_exists)

