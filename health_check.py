import shutil
import os

# Function to check disk usage
def check_disk_usage():
    total, used, free = shutil.disk_usage("C:\\")

    total_gb = total // (2**30)
    used_gb = used // (2**30)
    free_gb = free // (2**30)

    usage_percent = (used / total) * 100

    print("=== Disk Usage ===")
    print(f"Total: {total_gb} GB")
    print(f"Used: {used_gb} GB")
    print(f"Free: {free_gb} GB")
    print(f"Usage: {usage_percent:.2f}%")

    return usage_percent


# Function to check folder size
def get_folder_size(folder_path):
    total_size = 0

    for dirpath, dirnames, filenames in os.walk(folder_path):
        for f in filenames:
            fp = os.path.join(dirpath, f)

            if os.path.exists(fp):
                total_size += os.path.getsize(fp)

    size_mb = total_size / (1024 * 1024)

    print("\n=== Folder Size ===")
    print(f"Folder: {folder_path}")
    print(f"Size: {size_mb:.2f} MB")

    return size_mb


# MAIN EXECUTION
if __name__ == "__main__":
    usage = check_disk_usage()

    # Change path as needed
    folder_size = get_folder_size("test_folder")

    # Alert condition
if usage > 85:
    print("\n🚨 CRITICAL: Disk usage above 85%")
elif usage > 70:
    print("\n⚠ WARNING: Disk usage above 70%")
else:
    print("\n✅ Disk usage is normal")