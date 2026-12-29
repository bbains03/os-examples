import os

absolute_path = os.path.abspath("README.md")

rel_path = os.path.relpath(absolute_path)

print(absolute_path)
print(rel_path)