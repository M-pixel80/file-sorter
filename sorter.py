import os
import shutil

folder = "."
count = 0

for file in os.listdir(folder):
    if os.path.isfile(file) and file != "sorter.py":
        ext = file.split(".")[-1].lower()
        target = os.path.join(folder, ext)
        os.makedirs(target, exist_ok=True)
        shutil.move(file, os.path.join(target, file))
        count += 1

print(f"sorted successfully ({count} files)")
