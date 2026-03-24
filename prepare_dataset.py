import os
import shutil
import random

# Path where your MRL dataset is extracted
source_dir = "dataset/mrlEyes_2018_01"

# Target dataset path
base_dir = "dataset"

train_open = os.path.join(base_dir, "train/open")
train_closed = os.path.join(base_dir, "train/closed")
test_open = os.path.join(base_dir, "test/open")
test_closed = os.path.join(base_dir, "test/closed")

# Create folders
for folder in [train_open, train_closed, test_open, test_closed]:
    os.makedirs(folder, exist_ok=True)

# Collect all images
all_images = []

for subdir, dirs, files in os.walk(source_dir):
    for file in files:
        if file.endswith(".png"):
            all_images.append(os.path.join(subdir, file))

# Shuffle data
random.shuffle(all_images)

# Split ratio
split_ratio = 0.8
split_index = int(len(all_images) * split_ratio)

train_data = all_images[:split_index]
test_data = all_images[split_index:]

# Function to move files
def move_files(files, train=True):
    for file in files:
        filename = os.path.basename(file)
        
        # Get eye state (5th value)
        parts = filename.split("_")
        eye_state = parts[4]

        if eye_state == "1":  # open
            dest = train_open if train else test_open
        else:  # closed
            dest = train_closed if train else test_closed

        shutil.copy(file, os.path.join(dest, filename))

# Move files
move_files(train_data, train=True)
move_files(test_data, train=False)

print("Dataset prepared successfully ✅")