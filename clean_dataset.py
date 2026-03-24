from PIL import Image
import os

def clean_folder(folder_path):
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        
        try:
            with Image.open(file_path) as img:
                img.verify()  # check if valid
        except:
            print(f"Removing corrupted file: {file_path}")
            os.remove(file_path)

# Paths
folders = [
    "dataset/train/open",
    "dataset/train/closed",
    "dataset/test/open",
    "dataset/test/closed"
]

for folder in folders:
    clean_folder(folder)

print("Dataset cleaned successfully ✅")