import yaml
from pathlib import Path

# --- Configuration ---
DATA_DIR = Path("/Users/dhanush/epics/trash-det/dataset")
ORIGINAL_YAML = DATA_DIR / "data.yaml"

# ❗️ This map is configured for your 59 classes
NEW_CLASS_MAP = {
    'bottle': [
        'Clear plastic bottle', 
        'Other plastic bottle', 
        'Glass bottle'
    ],
    'can': [
        'Drink can', 
        'Food Can'
    ],
    'wrapper_or_film': [
        'Crisp packet', 
        'Other plastic wrapper', 
        'Plastic film',
        'Wrapping paper',
        'Aluminium blister pack',
        'Carded blister pack'
    ],
    'trash_bag': [
        'Garbage bag', 
        'Polypropylene bag', 
        'Single-use carrier bag'
    ],
    'other_trash': [
        'Aerosol', 'Battery', 'Broken glass', 'Cigarette', 'Corrugated carton',
        'Disposable food container', 'Disposable plastic cup', 'Drink carton',
        'Egg carton', 'Foam cup', 'Foam food container', 'Food waste',
        'Glass cup', 'Glass jar', 'Magazine paper', 'Meal carton',
        'Metal bottle cap', 'Metal lid', 'Normal paper', 'Other carton',
        'Other plastic', 'Other plastic container', 'Other plastic cup', 'Paper bag',
        'Paper cup', 'Paper straw', 'Pizza box', 'Plastic bottle cap',
        'Plastic glooves', 'Plastic lid', 'Plastic straw', 'Plastic utensils',
        'Pop tab', 'Rope - strings', 'Scrap metal', 'Shoe', 'Six pack rings',
        'Spread tub', 'Squeezable tube', 'Styrofoam piece', 'Tissues',
        'Toilet tube', 'Tupperware', 'Unlabeled litter'
        # The 'json' class from your list is ignored.
    ]
}
# ---------------------

def remap():
    """
    Reads the original YAML, rewrites all label files with new class indices,
    and creates a new YAML file for the remapped dataset.
    """
    print("Loading original dataset configuration...")
    try:
        with open(ORIGINAL_YAML, 'r') as f:
            original_data = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"❌ ERROR: Original '{ORIGINAL_YAML}' not found. Make sure it's in your data directory.")
        return

    old_names = original_data.get('names', [])
    if not old_names:
        print("❌ ERROR: Could not find 'names' list in original YAML.")
        return
        
    old_names_map = {name: i for i, name in enumerate(old_names)}
    new_names = list(NEW_CLASS_MAP.keys())
    print(f"✅ New simplified classes will be: {new_names}")

    # Create a mapping from the old class index to the new class index
    old_idx_to_new_idx = {}
    for new_idx, (new_name, old_names_list) in enumerate(NEW_CLASS_MAP.items()):
        for old_name in old_names_list:
            if old_name in old_names_map:
                old_idx = old_names_map[old_name]
                old_idx_to_new_idx[old_idx] = new_idx

    # Process train, valid, and test folders
    for split in ['train', 'valid', 'test']:
        labels_dir = DATA_DIR / split / "labels"
        if not labels_dir.exists():
            continue
        
        print(f"\nProcessing '{split}' labels...")
        modified_count = 0
        for label_file in labels_dir.glob("*.txt"):
            temp_lines = []
            with open(label_file, 'r') as f:
                lines = f.readlines()
            
            for line in lines:
                parts = line.strip().split()
                if not parts: continue
                old_class_idx = int(parts[0])
                
                # If the old class is in our map, write the new class index
                if old_class_idx in old_idx_to_new_idx:
                    new_class_idx = old_idx_to_new_idx[old_class_idx]
                    new_line = f"{new_class_idx} {' '.join(parts[1:])}"
                    temp_lines.append(new_line)
            
            # Write the modified lines back to the file
            with open(label_file, 'w') as f:
                f.write("\n".join(temp_lines))
            modified_count +=1
        print(f"Finished processing {modified_count} files in '{split}'.")

    # Create the new YAML file for training
    new_yaml_path = DATA_DIR / "data_remapped.yaml"
    
    # Get paths from original yaml to preserve their structure
    train_path = original_data.get('train', str(DATA_DIR/'train'/'images'))
    val_path = original_data.get('val', str(DATA_DIR/'valid'/'images'))
    test_path = original_data.get('test', str(DATA_DIR/'test'/'images'))
    
    new_yaml_data = {
        'train': train_path,
        'val': val_path,
        'test': test_path,
        'nc': len(new_names),
        'names': new_names
    }

    with open(new_yaml_path, 'w') as f:
        yaml.dump(new_yaml_data, f, sort_keys=False)

    print(f"\n✅ Remapping complete! New configuration saved to '{new_yaml_path}'")
    print("You can now use this new YAML file for training.")

if __name__ == '__main__':
    remap()