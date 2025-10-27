import os
from pathlib import Path
import shutil

# --- CONFIGURATION ---
# ❗️ 1. Set the path to the folder containing all your images.
IMAGES_SOURCE_DIR = Path("/Users/dhanush/epics/trash-det/dataset/valid/images")

# ❗️ 2. Set the path to the folder containing all your .txt label files.
LABELS_SOURCE_DIR = Path("/Users/dhanush/epics/trash-det/dataset/valid/labels")

# ❗️ 3. Set the path to the folder where you want to save the smaller batches.
OUTPUT_DIR = Path("/Users/dhanush/epics/trash-det/dataset/valid/new")

# ❗️ 4. Set how many images you want in each small folder.
CHUNK_SIZE = 200
# ---------------------

def split_dataset():
    """
    Finds all images, splits them into chunks, and copies the corresponding
    images and label files into organized batch folders.
    """
    # Create the main output directory if it doesn't exist
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Get a list of all image files
    image_extensions = ['.jpg', '.jpeg', '.png']
    print("Finding all image files...")
    image_files = sorted([f for f in IMAGES_SOURCE_DIR.iterdir() if f.is_file() and f.suffix.lower() in image_extensions])
    
    file_count = len(image_files)
    if file_count == 0:
        print(f"❌ No images found in '{IMAGES_SOURCE_DIR}'. Please check the path.")
        return

    print(f"Found {file_count} images to process.")

    # Loop through the list of image files in chunks
    for i in range(0, file_count, CHUNK_SIZE):
        chunk = image_files[i:i + CHUNK_SIZE]
        batch_num = (i // CHUNK_SIZE) + 1
        
        # Create directories for the current batch
        batch_dir = OUTPUT_DIR / f"batch_{batch_num}"
        batch_images_dir = batch_dir / "images"
        batch_labels_dir = batch_dir / "labels"
        batch_images_dir.mkdir(parents=True, exist_ok=True)
        batch_labels_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"--> Processing Batch {batch_num} ({len(chunk)} files)...")
        
        for image_path in chunk:
            # Copy the image file
            shutil.copy(image_path, batch_images_dir)
            
            # Find and copy the corresponding label file
            label_filename = image_path.stem + ".txt"
            label_path = LABELS_SOURCE_DIR / label_filename
            
            if label_path.exists():
                shutil.copy(label_path, batch_labels_dir)
            
    print("\n✅ Splitting complete!")
    print(f"Dataset has been split into subfolders inside: {OUTPUT_DIR.resolve()}")

if __name__ == "__main__":
    # Safety check to make sure the user has updated the paths
    if "path/to" in str(IMAGES_SOURCE_DIR) or "all_trash_images" in str(IMAGES_SOURCE_DIR):
         print("❌ Error: Please update the IMAGES_SOURCE_DIR, LABELS_SOURCE_DIR, and OUTPUT_DIR variables in the script before running.")
    else:
        split_dataset()