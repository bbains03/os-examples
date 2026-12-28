import os 


os.makedirs("practice_output", exist_ok=True)

file_path = "practice_output/delete_me.txt"

with open(file_path, "w") as file:
    file.write("Temporary practice file")

os.remove(file_path)
file_exists = os.path.exists(file_path)
print(file_exists)
