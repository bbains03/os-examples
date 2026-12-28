import os 

old_path = "practice_output/old_folder"
new_path = "practice_output/new_folder"

if not os.path.exists(new_path):
    os.makedirs(old_path, exist_ok=True)
    os.rename(old_path, new_path)


ver_path = os.path.exists(new_path)

print(ver_path)