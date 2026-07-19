from pathlib import Path
import sys

# get dir from user input
directory = sys.argv[1] if len(sys.argv) > 1 else None

if not directory:
    sys.exit("Please specify a directory to organise")
    
# folder to organise
path = Path.home() / directory

if not path.is_dir():
    sys.exit("Directory does not exist")

# dictionary of sets
FILE_TYPES = {
    "Images": {".png", ".jpg", ".jpeg", ".svg"},
    "Documents": {".docx", ".xlsx", ".pdf", ".pptx", ".csv"},
    "Archives": {".zip", ".gz"},
    "Code": {".php", ".py", ".html", ".md", ".sh", ".js", ".sql"}
}
        
def process_file(entry, path):
    folder_name = get_target_folder(entry)
    folder_path = path / folder_name

    # print(f"{entry.name} -> {folder_path}")
    try:
        folder_path.mkdir(exist_ok=True)
    except OSError:
        print(f"Could not create folder: {folder_path}")
        return
    
    move_file(entry, folder_path)
    
# return folder name based on ext
def get_target_folder(entry):
    ext = entry.suffix.lower()

    for folder, extensions in FILE_TYPES.items():
        if ext in extensions:
            return folder
        
    return "Misc"

def move_file(entry, folder):
    # try to move file to specified folder 
    destination = folder / entry.name
    
    # print(f"Moving: {entry.name}")
    # print(f"       to: {destination}")
    
    try:
        entry.rename(destination)
    except OSError:
        print(f"Could not move {entry.name}")

# loop over dir
for entry in path.iterdir():
    if not entry.name.startswith(".") and entry.is_file():
        process_file(entry, path)

print("Directory organised")