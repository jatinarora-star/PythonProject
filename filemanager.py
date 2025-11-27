import os
import shutil

path = input("Enter folder path: ").strip()

if not os.path.exists(path):
    print("❌ Invalid path! Please check again.")
else:
    # Walk through all folders and subfolders
    for root, folders, files in os.walk(path):
        for file in files:
            full_path = os.path.join(root, file)
            name, ext = os.path.splitext(file)
            ext = ext[1:] if ext else "no_extension"

            # Create destination folder for each extension
            folder_path = os.path.join(path, ext)
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)

            # Move file only if it's not already in the correct folder
            if root != folder_path:
                shutil.move(full_path, os.path.join(folder_path, file))
                print(f"Moved: {file} -> {ext}/")

print("\n✅ All files organized successfully including subfolders!")