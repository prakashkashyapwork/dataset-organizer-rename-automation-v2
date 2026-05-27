import os
import shutil

# INPUT folder
input_folder = "input_files"

# OUTPUT folder
output_folder = "organized_files"

# Create output folder
os.makedirs(output_folder, exist_ok=True)

# Read all files
files = os.listdir(input_folder)

# Create category folders
images_path = os.path.join(output_folder, "Images")
pdfs_path = os.path.join(output_folder, "PDFs")
texts_path = os.path.join(output_folder, "Texts")

os.makedirs(images_path, exist_ok=True)
os.makedirs(pdfs_path, exist_ok=True)
os.makedirs(texts_path, exist_ok=True)

# Image counter
image_counter = 1

# Process files
for file in files:

    source_path = os.path.join(input_folder, file)

    # Skip folders
    if os.path.isdir(source_path):
        continue

    # File extension
    ext = file.lower().split(".")[-1]

    # IMAGE FILES
    if ext in ["jpg", "jpeg", "png"]:

        destination = images_path

        new_name = f"image_{image_counter}.{ext}"

        destination_path = os.path.join(destination, new_name)

        image_counter += 1

    # PDF FILES
    elif ext == "pdf":

        destination = pdfs_path

        destination_path = os.path.join(destination, file)

    # TEXT FILES
    elif ext == "txt":

        destination = texts_path

        destination_path = os.path.join(destination, file)

    else:
        print(f"Skipped unsupported file: {file}")
        continue

    # Move file
    shutil.move(source_path, destination_path)

    print(f"Moved: {file} -> {destination_path}")

print("\nFILES MOVED SUCCESSFULLY ☺")