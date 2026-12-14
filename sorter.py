import os
import shutil

folder = "."

for file in os.listdir(folder):
    if os.path.isfile(file) and file != "sorter.py":
        ext = file.split(".")[-1].lower()
        target = os.path.join(folder, ext)
        os.makedirs(target, exist_ok=True)
        shutil.move(file, os.path.join(target, file))

print("sorted successfully")

