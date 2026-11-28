import os
import shutil

def file_and_dir_ops():
    with open("data.txt", "w") as f:
        f.write("Important data content.")
    print("Created data.txt")

    shutil.copyfile("data.txt", "backup.txt")
    print("Copied content to backup.txt")

    if os.path.exists("data_backup.txt"):
        os.remove("data_backup.txt")
    os.rename("backup.txt", "data_backup.txt")
    print("Renamed backup.txt to data_backup.txt")

    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, "log1.txt")
    with open(log_file, "w") as f:
        f.write("Log Entry: System initialization complete.\n")
    print("Created directory logs and file log1.txt")

    os.remove(log_file)
    print("Deleted log1.txt")
    os.rmdir(log_dir)
    print("Removed directory logs")

    for f in ["data.txt", "data_backup.txt"]:
        if os.path.exists(f):
            os.remove(f)

def main():
    file_and_dir_ops()

if __name__ == "__main__":
    main()
