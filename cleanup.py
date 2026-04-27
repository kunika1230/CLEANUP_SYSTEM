print("TASK STARTED")

import os
import time
import json
import shutil
from logger import log_info, log_error
print("SCRIPT STARTED")
# Load config
with open("config.json") as f:
    config = json.load(f)

directory = config["directory"]
backup_dir = config["backup_directory"]
days_old = config["days_old"]
allowed_extensions = config["allowed_extensions"]

# Create backup folder if not exists
if not os.path.exists(backup_dir):
    os.makedirs(backup_dir)

current_time = time.time()

def is_old(file_path):
    file_age = current_time - os.path.getmtime(file_path)
    return file_age > days_old * 86400

def is_allowed(filename):
    return any(filename.endswith(ext) for ext in allowed_extensions)

def process_files():
    try:
        for filename in os.listdir(directory):
            file_path = os.path.join(directory, filename)

            if os.path.isfile(file_path):
                if is_old(file_path) and is_allowed(filename):
                    try:
                        shutil.move(file_path, os.path.join(backup_dir, filename))
                        log_info(f"Moved file: {filename} to backup")
                    except Exception as e:
                        log_error(f"Error moving {filename}: {str(e)}")

    except Exception as e:
        log_error(f"Error processing directory: {str(e)}")

if __name__ == "__main__":
    process_files()
    print("Cleanup completed. Check logs for details.")

print("TASK FINISHED")
