import os
import shutil
from config import file_types

def organize_files(directory):

    if not os.path.isdir(directory):
        raise ValueError(f"Invalid directory: {directory}")

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)

        if os.path.isfile(file_path):
            move_file(directory, filename, )
                        

def move_file(directory: str, filename: str) -> None: 

    file_ext = os.path.splitext(filename)[1].lower()

    target_folder = get_target_folder(file_ext)
    target_path= os.path.join(directory, target_folder)

    os.makedirs(target_path, exist_ok=True)
        
    try:
        shutil.move(os.path.join(directory, filename), os.path.join(target_path, filename))
    except shutil.Error as err:
        print (f"Error moving file: {filename} - {err}")

def get_target_folder(extension: str) -> str:
    for folder, extensions in file_types.items():
        if extension in extensions:
            return folder
    return "Others"

