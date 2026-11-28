import os

def basic_file_ops():
    filename = "demo.txt"
    f = open(filename, "w")
    f.write("Hello, Welcome to Python File Handling!\n")
    f.close()
    print("File closed status after closing:", f.closed)

    f = open(filename, "r")
    content = f.read()
    print("File content:\n" + content)
    f.close()

def file_attributes():
    f = open("demo.txt", "r")
    print("Name:", f.name)
    print("Mode:", f.mode)
    print("Closed:", f.closed)
    print("Readable:", f.readable())
    print("Writable:", f.writable())
    f.close()

def student_records():
    with open("student.txt", "w") as f:
        f.write("Aman, 85\n")
        f.write("Rohit, 92\n")

    with open("student.txt", "a") as f:
        f.write("Sneha, 88\n")

    with open("student.txt", "r") as f:
        print("Updated student records:\n" + f.read())

def tell_and_seek():
    with open("demo.txt", "r") as f:
        print("Initial pointer:", f.tell())
        chunk = f.read(5)
        print("Read 5 chars:", chunk)
        print("Pointer after 5 chars:", f.tell())
        f.seek(0)
        print("Pointer reset to start:", f.tell())

def main():
    print("=== 1. Basic File Ops ===")
    basic_file_ops()
    print("\n=== 2. File Attributes ===")
    file_attributes()
    print("\n=== 3. Student Records ===")
    student_records()
    print("\n=== 4. Tell & Seek ===")
    tell_and_seek()

    for temp in ["demo.txt", "student.txt"]:
        if os.path.exists(temp):
            os.remove(temp)

if __name__ == "__main__":
    main()
