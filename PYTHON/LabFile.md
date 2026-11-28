# BRAINWARE UNIVERSITY
### Department of Computational Sciences & Applications
### Master of Computer Applications (MCA) – 1st Semester
---
## SUBJECT: Problem Solving Using Python (MCA17400)
## COMPLETE LABORATORY ASSIGNMENT COPY

---

# FRONT PAGE FORMAT
```text
========================================================================================
                               BRAINWARE UNIVERSITY
                      DEPARTMENT OF COMPUTATIONAL SCIENCES & CSS
                                    KOLKATA
                                      
                         LABORATORY ASSIGNMENT COPY
                Course: Problem Solving Using Python Lab (MCA17400)
                                 Academic Session: 2026-27

Name of Student : _________________________________
Roll Number     : _________________________________
Registration No : _________________________________
Semester        : MCA 1st Semester
Faculty In-Charge: Dr. Rahul Kumar Ghosh (Associate Professor & CSS)
========================================================================================
```

---

# INDEX PAGE FORMAT
| Sl. No. | Assignment No. | Title of Program | Page No. | Date | Signature |
|:---:|:---:|---|:---:|:---:|:---:|
| 1 | Assignment 1 | Conditional Statements, Greatest Number & Student Grade Calculator | | | |
| 2 | Assignment 2 | Loop Structures, Control Flow (`break`, `continue`, `pass`) & Patterns | | | |
| 3 | Assignment 3 | Collection Data Types: Lists, Tuples, Sets & Comprehensions | | | |
| 4 | Assignment 4 | Implementation of Selection Sort and Bubble Sort Algorithms | | | |
| 5 | Assignment 5 | Functions (Positional, Default, Keyword Arguments) & Recursion | | | |
| 6 | Assignment 6 | File Handling Basics, File Attributes & Pointer Manipulation (`tell`, `seek`) | | | |
| 7 | Assignment 7 | File & Directory Operations (Copy, Rename, Directory Management) | | | |
| 8 | Assignment 8 | Robust Exception Handling (`try`, `except`, `finally`, Multiple Exceptions) | | | |
| 9 | Assignment 9 | Object-Oriented Programming (Classes, Methods, Attribute Modification & Lifecycle) | | | |
| 10 | Assignment 10 | Scientific Computing with NumPy (Array Creation, Reshaping, Broadcasting) | | | |
| 11 | Assignment 11 | Data Analysis with Pandas (Reading CSV, Missing Value Handling, Filtering) | | | |
| 12 | Assignment 12 | Data Visualization with Matplotlib & Seaborn (Subplots, Distributions) | | | |
| 13 | Assignment 13 | Case Study 1: Exploratory Data Analysis & Trends on Student Records | | | |
| 14 | Assignment 14 | Case Study 2: COVID-19 State-wise Time-Series & Impact Analysis | | | |

---

# ASSIGNMENT 1: Decision Making and Conditions

### a) Problem Definition:
1. Write a program to check whether a number is even or odd.
2. Write a program to determine whether a number is positive, negative, or zero.
3. Program to find the greatest among three numbers.
4. Check whether a year entered by the user is a leap year.
5. Student grade calculator:
   - If percentage > 85 -> A grade
   - 75 <= percentage <= 85 -> B grade
   - 50 <= percentage < 75 -> C grade
   - 30 <= percentage < 50 -> D grade
   - percentage < 30 -> Fail

### b) Algorithm:
- **Even/Odd:** Compute `n % 2`. If remainder equals 0, number is Even; otherwise, Odd.
- **Sign Check:** Test condition `n > 0` (Positive), `elif n < 0` (Negative), `else` (Zero).
- **Greatest of Three:** Compare `a` with `b` and `c`. If `a >= b and a >= c`, return `a`. If `b >= a and b >= c`, return `b`. Else return `c`.
- **Leap Year:** If `(year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)`, return True.
- **Grade Calculator:** Evaluate percentage sequentially through `if-elif-else` branches.

### c) Program:
```python
def is_even_or_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

def check_sign(n):
    if n > 0:
        return "Positive"
    elif n < 0:
        return "Negative"
    return "Zero"

def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    return c

def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def calculate_grade(percentage):
    if percentage > 85:
        return "A grade"
    elif percentage >= 75:
        return "B grade"
    elif percentage >= 50:
        return "C grade"
    elif percentage >= 30:
        return "D grade"
    return "Fail"

if __name__ == "__main__":
    print("1. Even or Odd (7):", is_even_or_odd(7))
    print("2. Number Sign (-15):", check_sign(-15))
    print("3. Greatest among (10, 25, 15):", greatest_of_three(10, 25, 15))
    print("4. Is 2024 Leap Year?:", is_leap_year(2024))
    print("5. Grade for 78%:", calculate_grade(78))
```

### d) Output:
```text
1. Even or Odd (7): Odd
2. Number Sign (-15): Negative
3. Greatest among (10, 25, 15): 25
4. Is 2024 Leap Year?: True
5. Grade for 78%: B grade
```

---

# ASSIGNMENT 2: Looping, Control Statements & Patterns

### a) Problem Definition:
1. Write a program to print the first N natural numbers using a for loop.
2. Write a program to calculate the factorial of a number using a while loop.
3. Demonstrate the use of break, continue, and pass in separate programs:
   - Exit a loop early using break.
   - Skip printing a specific number using continue.
   - Use pass in a loop body placeholder.
4. Program to print patterns using nested loops:
   *
   * *
   * * *
   * * * *
5. Reverse triangle pattern:
   * * * *
   * * *
   * *
   *
6. Print numbers in steps of 5 between 0 and 50 using range().
7. Use range() to create countdown from 10 to 1.

### b) Algorithm:
- **Factorial:** Initialize `fact = 1, i = 1`. In `while i <= n`, update `fact = fact * i` and `i = i + 1`.
- **Patterns:** Outer loop runs row index `1 to 4`. Inner print prints `* ` multiplied by current row index.
- **Range:** Use `range(start, stop, step)`.

### c) Program:
```python
def print_first_n(n):
    print(f"First {n} natural numbers:")
    for i in range(1, n + 1):
        print(i, end=" ")
    print()

def factorial_while(n):
    fact, i = 1, 1
    while i <= n:
        fact *= i
        i += 1
    return fact

def demo_control_statements():
    print("Demo break (exit at 4):")
    for i in range(1, 10):
        if i == 4:
            break
        print(i, end=" ")
    print()

    print("Demo continue (skip 3):")
    for i in range(1, 6):
        if i == 3:
            continue
        print(i, end=" ")
    print()

def print_patterns():
    print("Pattern 1:")
    for i in range(1, 5):
        print("* " * i)

    print("Pattern 2 (Reverse):")
    for i in range(4, 0, -1):
        print("* " * i)

if __name__ == "__main__":
    print_first_n(5)
    print("Factorial of 5:", factorial_while(5))
    demo_control_statements()
    print_patterns()
    print("Steps of 5 (0 to 50):", list(range(0, 51, 5)))
    print("Countdown 10 to 1:", list(range(10, 0, -1)))
```

### d) Output:
```text
First 5 natural numbers:
1 2 3 4 5 
Factorial of 5: 120
Demo break (exit at 4):
1 2 3 
Demo continue (skip 3):
1 2 4 5 
Pattern 1:
* 
* * 
* * * 
* * * * 
Pattern 2 (Reverse):
* * * * 
* * * 
* * 
* 
Steps of 5 (0 to 50): [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
Countdown 10 to 1: [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
```

---

# ASSIGNMENT 3: Lists, Tuples, Sets and Comprehensions

### a) Problem Definition:
1. Create a list of integers from 1 to 10.
2. Perform:
   - append(), insert() operations.
   - Update and delete specific elements using index and value.
   - Sort and reverse the list.
   - Slice the list (e.g., first 5 elements, every second element).
   - Use list comprehension to generate a list of squares of even numbers.
3. Create tuples with:
   - Mixed types (e.g., (1, 'Python', 3.14)),
   - Single-element tuple: (5,),
   - Nested tuples: (1, (2, 3), 4).
4. Demonstrate:
   - Tuple unpacking,
   - Access by indexing,
   - Methods like count() and index().
5. Create a set from a list with duplicates.
6. Apply:
   - add(), remove() methods,
   - union(), intersection(), difference() with other sets.
7. Use set comprehension to find squares of numbers divisible by 3.

### b) Algorithm:
1. Initialize Python list, manipulate with built-in methods.
2. Demonstrate immutability and unpacking of tuples: `a, b, c = my_tuple`.
3. Perform mathematical set operations on unique collections.

### c) Program:
```python
def list_operations():
    numbers = list(range(1, 11))
    print("Initial List:", numbers)

    numbers.append(11)
    numbers.insert(0, 0)
    print("After Append & Insert:", numbers)

    numbers[1] = 99
    del numbers[-1]
    print("After Update & Delete:", numbers)

    numbers.sort()
    print("Sorted List:", numbers)
    numbers.reverse()
    print("Reversed List:", numbers)

    print("Slice first 5:", numbers[:5])
    print("Slice every 2nd:", numbers[::2])

    even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
    print("Even Squares (Comprehension):", even_squares)

def tuple_operations():
    mixed = (1, "Python", 3.14)
    single = (5,)
    nested = (1, (2, 3), 4)

    a, b, c = mixed
    print("\nUnpacked Tuple:", a, b, c)
    print("Indexing nested tuple:", nested[1][0])
    print("Count of 1 in (1, 2, 1, 3):", (1, 2, 1, 3).count(1))
    print("Index of 'Python':", mixed.index("Python"))

def set_operations():
    raw_list = [1, 2, 2, 3, 4, 4, 5]
    num_set = set(raw_list)
    print("\nSet from list (duplicates removed):", num_set)

    num_set.add(6)
    num_set.remove(1)
    print("After Add & Remove:", num_set)

    other = {4, 5, 6, 7, 8}
    print("Union:", num_set.union(other))
    print("Intersection:", num_set.intersection(other))
    print("Difference:", num_set.difference(other))

    div_by_3_squares = {x**2 for x in range(1, 16) if x % 3 == 0}
    print("Squares divisible by 3 (Set Comprehension):", div_by_3_squares)

if __name__ == "__main__":
    list_operations()
    tuple_operations()
    set_operations()
```

### d) Output:
```text
Initial List: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
After Append & Insert: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
After Update & Delete: [0, 99, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Sorted List: [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 99]
Reversed List: [99, 10, 9, 8, 7, 6, 5, 4, 3, 2, 0]
Slice first 5: [99, 10, 9, 8, 7]
Slice every 2nd: [99, 9, 7, 5, 3, 0]
Even Squares (Comprehension): [4, 16, 36, 64, 100]

Unpacked Tuple: 1 Python 3.14
Indexing nested tuple: 2
Count of 1 in (1, 2, 1, 3): 2
Index of 'Python': 1

Set from list (duplicates removed): {1, 2, 3, 4, 5}
After Add & Remove: {2, 3, 4, 5, 6}
Union: {2, 3, 4, 5, 6, 7, 8}
Intersection: {4, 5, 6}
Difference: {2, 3}
Squares divisible by 3 (Set Comprehension): {225, 36, 9, 144, 81}
```

---

# ASSIGNMENT 4: Sorting Algorithms (Selection & Bubble Sort)

### a) Problem Definition:
1. Implement the selection sort algorithm in Python.
2. Display the selection and swapping process clearly.
3. Allow user input for the list to be sorted.
4. Implement the bubble sort algorithm in Python.
5. Show intermediate steps of each iteration.
6. Sort the same list and compare results with selection sort.
7. Show sorted outputs side-by-side.
8. Discuss performance or iteration count differences in comments.

### b) Algorithm:
- **Selection Sort:** Find minimum element in unsorted subarray, swap it with element at current starting index. Repeat for $N-1$ passes.
- **Bubble Sort:** Compare adjacent elements $j$ and $j+1$. If $A[j] > A[j+1]$, swap them. Stop early if no swaps occur.

### c) Program:
```python
def selection_sort(arr):
    a = arr.copy()
    n = len(a)
    print("\n--- Selection Sort Passes ---")
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if a[j] < a[min_idx]:
                min_idx = j
        a[i], a[min_idx] = a[min_idx], a[i]
        print(f"Step {i + 1}: {a}")
    return a

def bubble_sort(arr):
    a = arr.copy()
    n = len(a)
    print("\n--- Bubble Sort Passes ---")
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        print(f"Pass {i + 1}: {a}")
        if not swapped:
            break
    return a

if __name__ == "__main__":
    sample = [64, 25, 12, 22, 11]
    print("Original List:", sample)
    selection_sort(sample)
    bubble_sort(sample)
```

### d) Output:
```text
Original List: [64, 25, 12, 22, 11]

--- Selection Sort Passes ---
Step 1: [11, 25, 12, 22, 64]
Step 2: [11, 12, 25, 22, 64]
Step 3: [11, 12, 22, 25, 64]
Step 4: [11, 12, 22, 25, 64]
Step 5: [11, 12, 22, 25, 64]

--- Bubble Sort Passes ---
Pass 1: [25, 12, 22, 11, 64]
Pass 2: [12, 22, 11, 25, 64]
Pass 3: [12, 11, 22, 25, 64]
Pass 4: [11, 12, 22, 25, 64]
Pass 5: [11, 12, 22, 25, 64]
```

---

# ASSIGNMENT 5: Functions, Arguments & Recursion

### a) Problem Definition:
1. Define a function to calculate the square of a number (using positional argument).
2. Define a function for the area of a rectangle with a default value for breadth.
3. Define a function using keyword arguments to print employee details.
4. Write a function that returns both sum and product of two given numbers.
5. Write the following using recursive functions:
   a) Factorial of a number.
   b) nth Fibonacci number.
   c) Power calculation (x^n).

### b) Algorithm:
- **Recursion Base Cases:**
  - `Factorial(n)`: if $n \le 1$ return 1, else $n \times \text{Factorial}(n-1)$.
  - `Fibonacci(n)`: if $n \le 0$ return 0, if $n = 1$ return 1, else $F(n-1) + F(n-2)$.
  - `Power(x, n)`: if $n = 0$ return 1, else $x \times \text{Power}(x, n-1)$.

### c) Program:
```python
def square(num):
    return num * num

def rect_area(length, breadth=5):
    return length * breadth

def print_employee(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

def sum_and_product(a, b):
    return (a + b, a * b)

def fact_rec(n):
    return 1 if n <= 1 else n * fact_rec(n - 1)

def fib_rec(n):
    if n <= 0: return 0
    elif n == 1: return 1
    return fib_rec(n - 1) + fib_rec(n - 2)

def power_rec(x, n):
    return 1 if n == 0 else x * power_rec(x, n - 1)

if __name__ == "__main__":
    print("Square of 6:", square(6))
    print("Rectangle Area (default breadth=5):", rect_area(10))
    print("Rectangle Area (custom breadth=8):", rect_area(10, 8))
    print("\nEmployee Details:")
    print_employee(name="Rahul", role="Developer", exp="3 Years")
    s, p = sum_and_product(4, 5)
    print(f"\nSum: {s}, Product: {p}")
    print("\n=== Recursion ===")
    print("Factorial(5):", fact_rec(5))
    print("7th Fibonacci number:", fib_rec(7))
    print("2^5:", power_rec(2, 5))
```

### d) Output:
```text
Square of 6: 36
Rectangle Area (default breadth=5): 50
Rectangle Area (custom breadth=8): 80

Employee Details:
name: Rahul
role: Developer
exp: 3 Years

Sum: 9, Product: 20

=== Recursion ===
Factorial(5): 120
7th Fibonacci number: 13
2^5: 32
```

---

# ASSIGNMENT 6: File Handling Basics & Pointer Manipulation

### a) Problem Definition:
1. Write a Python program to:
   a) Open a text file in write mode and write some data into it.
   b) Read and print the contents using the read() method.
   c) Close the file properly and print a message once closed.
2. Open a file in different modes (r, w, a, r+) and print file attributes like:
   - name, mode, closed, readable(), writable().
3. Write a program to:
   a) Create a file named student.txt.
   b) Add student name and marks.
   c) Append additional student records without overwriting existing content.
4. Demonstrate:
   a) Use of tell() to get the current file pointer.
   b) Use of seek() to move the pointer and read data from a specific position.

### b) Algorithm:
- Use `open("filename", "mode")` and `close()` or `with open(...)` context manager.
- `f.tell()` returns the byte position of pointer.
- `f.seek(offset)` sets pointer position.

### c) Program:
```python
import os

def main():
    filename = "demo.txt"
    f = open(filename, "w")
    f.write("Hello, Welcome to Python File Handling!\n")
    f.close()
    print("File closed status after closing:", f.closed)

    f = open(filename, "r")
    print("File content:\n" + f.read())
    print("Attributes -> Name:", f.name, "| Mode:", f.mode, "| Readable:", f.readable())
    f.close()

    with open("student.txt", "w") as sf:
        sf.write("Aman, 85\nRohit, 92\n")
    with open("student.txt", "a") as sf:
        sf.write("Sneha, 88\n")
    with open("student.txt", "r") as sf:
        print("Updated student records:\n" + sf.read())

    with open(filename, "r") as f:
        print("Initial pointer:", f.tell())
        print("Read 5 chars:", f.read(5))
        print("Pointer after read:", f.tell())
        f.seek(0)
        print("Pointer after seek(0):", f.tell())

    for t in [filename, "student.txt"]:
        if os.path.exists(t): os.remove(t)

if __name__ == "__main__":
    main()
```

### d) Output:
```text
File closed status after closing: True
File content:
Hello, Welcome to Python File Handling!

Attributes -> Name: demo.txt | Mode: r | Readable: True
Updated student records:
Aman, 85
Rohit, 92
Sneha, 88

Initial pointer: 0
Read 5 chars: Hello
Pointer after read: 5
Pointer after seek(0): 0
```

---

# ASSIGNMENT 7: File & Directory Management

### a) Problem Definition:
1. Create a file data.txt and copy its content into backup.txt.
2. Rename backup.txt to data_backup.txt.
3. Create a directory called logs, and inside it:
   a) Create a file log1.txt.
   b) Write log entries into it.
4. Delete log1.txt and then remove the logs directory.

### b) Algorithm:
- Use `shutil.copyfile()` to copy file contents.
- Use `os.rename()` to rename files.
- Use `os.makedirs()` to create directory and `os.rmdir()` to remove empty directory.

### c) Program:
```python
import os
import shutil

def main():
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
        if os.path.exists(f): os.remove(f)

if __name__ == "__main__":
    main()
```

### d) Output:
```text
Created data.txt
Copied content to backup.txt
Renamed backup.txt to data_backup.txt
Created directory logs and file log1.txt
Deleted log1.txt
Removed directory logs
```

---

# ASSIGNMENT 8: Exception Handling

### a) Problem Definition:
1. Write programs to demonstrate exception handling for:
   a) Division by zero (ZeroDivisionError).
   b) Invalid file access (e.g., opening a non-existent file: FileNotFoundError).
   c) Handling ValueError during type conversion.
2. Write a program to:
   a) Prompt user input.
   b) Perform a calculation inside try.
   c) Handle error in except.
   d) Print a final cleanup message in finally regardless of success or failure.
3. Create a program with try block that can raise multiple exceptions and handle them using different except blocks (e.g., IndexError, TypeError, FileNotFoundError).

### b) Algorithm:
1. Enclose risky calculation or operation in `try` block.
2. Intercept error via matching `except ExceptionType as err`.
3. Provide `finally` block to execute mandatory cleanup code.

### c) Program:
```python
def demonstrate_exceptions():
    print("1. Division by zero:")
    try:
        result = 10 / 0
    except ZeroDivisionError as err:
        print("   Handled:", err)

    print("2. Invalid file access:")
    try:
        file = open("not_found.txt", "r")
        file.close()
    except FileNotFoundError as err:
        print("   Handled:", err)

    print("3. ValueError during type conversion:")
    try:
        value = int("abc")
    except ValueError as err:
        print("   Handled:", err)

def try_except_finally_demo():
    print("\n--- Try-Except-Finally Demo ---")
    try:
        num, den = 50, 10
        print("Result:", num / den)
    except ZeroDivisionError as err:
        print("Error:", err)
    finally:
        print("Cleanup: This block always executes.")

def multiple_exceptions_demo():
    print("\n--- Multiple Exceptions Handling ---")
    items = [10, 20]
    try:
        val = items[5]
    except IndexError as err:
        print("Caught IndexError:", err)
    except TypeError as err:
        print("Caught TypeError:", err)
    except FileNotFoundError as err:
        print("Caught FileNotFoundError:", err)

if __name__ == "__main__":
    demonstrate_exceptions()
    try_except_finally_demo()
    multiple_exceptions_demo()
```

### d) Output:
```text
1. Division by zero:
   Handled: division by zero
2. Invalid file access:
   Handled: [Errno 2] No such file or directory: 'not_found.txt'
3. ValueError during type conversion:
   Handled: invalid literal for int() with base 10: 'abc'

--- Try-Except-Finally Demo ---
Result: 5.0
Cleanup: This block always executes.

--- Multiple Exceptions Handling ---
Caught IndexError: list index out of range
```

---

# ASSIGNMENT 9: Classes and Objects (OOP)

### a) Problem Definition:
1. Defining Classes and Objects:
   - Create a Student class with attributes: name, roll, and marks.
   - Initialize values using the __init__() method.
   - Create multiple objects and display their information using a method display().
2. Self and Method Invocation:
   - Add methods: update_marks() and print_grade().
   - Demonstrate the use of self to access and update attributes.
3. Modify and Delete Attributes:
   - Write a method to:
     * Modify an object’s attribute (e.g., update name or roll).
     * Delete a specific attribute and observe its behavior.
     * Use del to delete the entire object and handle any errors.

### b) Algorithm:
1. Define class with constructor `__init__(self, name, roll, marks)`.
2. Access instance variables using `self.attribute`.
3. Delete attribute with `del obj.marks` and object with `del obj`.

### c) Program:
```python
class Student:
    def __init__(self, name, roll, marks):
        self.name = name
        self.roll = roll
        self.marks = marks

    def display(self):
        print(f"Roll: {self.roll} | Name: {self.name} | Marks: {self.marks}")

    def update_marks(self, new_marks):
        self.marks = new_marks

    def print_grade(self):
        if self.marks >= 80: grade = "A"
        elif self.marks >= 60: grade = "B"
        elif self.marks >= 40: grade = "C"
        else: grade = "F"
        print(f"Grade for {self.name}: {grade}")

if __name__ == "__main__":
    s1 = Student("Aman", 101, 75)
    s1.display()
    s1.print_grade()

    print("\nUpdating Aman's marks to 92...")
    s1.update_marks(92)
    s1.display()
    s1.print_grade()

    print("\nModifying name attribute directly...")
    s1.name = "Aman Kumar"
    print("Updated Name:", s1.name)

    print("\nDeleting 'marks' attribute...")
    del s1.marks
    print("Has marks attribute?:", hasattr(s1, "marks"))
```

### d) Output:
```text
Roll: 101 | Name: Aman | Marks: 75
Grade for Aman: B

Updating Aman's marks to 92...
Roll: 101 | Name: Aman | Marks: 92
Grade for Aman: A

Modifying name attribute directly...
Updated Name: Aman Kumar

Deleting 'marks' attribute...
Has marks attribute?: False
```

---

# ASSIGNMENT 10: NumPy Arrays & Operations

### a) Problem Definition:
1. Creating NumPy Arrays:
   - Create 1D, 2D, and 3D arrays using numpy.array().
   - Check dimensions, shape, and data type.
2. Array Operations:
   - Perform element-wise operations on arrays.
   - Compute sum, mean, max, min, and standard deviation.
   - Use slicing to access rows, columns, and specific elements.
3. Array Reshaping and Broadcasting:
   - Reshape arrays using .reshape() and flatten using .ravel().
   - Demonstrate broadcasting by adding a scalar or vector to an array.
4. Mathematical Operations:
   - Apply np.sqrt(), np.exp(), np.log() on arrays.
   - Use np.dot() for matrix multiplication.

### b) Algorithm:
- Import `numpy as np`.
- Use `np.array()` and attributes `.shape`, `.ndim`, `.dtype`.
- Use `np.dot(m1, m2)` for linear algebra matrix product.

### c) Program:
```python
import numpy as np

def main():
    arr1d = np.array([1, 2, 3, 4])
    arr2d = np.array([[1, 2], [3, 4]])
    print("1D Array:", arr1d, "Shape:", arr1d.shape)
    print("2D Array:\n", arr2d, "Shape:", arr2d.shape)

    print("\n--- Operations ---")
    print("Add 5:\n", arr2d + 5)
    print("Sum:", arr2d.sum(), "| Mean:", arr2d.mean(), "| Std Dev:", round(arr2d.std(), 2))

    print("\n--- Reshape & Broadcasting ---")
    seq = np.arange(1, 7).reshape((2, 3))
    print("Reshaped (2x3):\n", seq)
    print("Broadcasting (+10):\n", seq + 10)

    m1 = np.array([[1, 2], [3, 4]])
    m2 = np.array([[2, 0], [1, 2]])
    print("\nMatrix Multiplication (np.dot):\n", np.dot(m1, m2))

if __name__ == "__main__":
    main()
```

### d) Output:
```text
1D Array: [1 2 3 4] Shape: (4,)
2D Array:
 [[1 2]
 [3 4]] Shape: (2, 2)

--- Operations ---
Add 5:
 [[6 7]
 [8 9]]
Sum: 10 | Mean: 2.5 | Std Dev: 1.12

--- Reshape & Broadcasting ---
Reshaped (2x3):
 [[1 2 3]
 [4 5 6]]
Broadcasting (+10):
 [[11 12 13]
 [14 15 16]]

Matrix Multiplication (np.dot):
 [[ 4  4]
 [10  8]]
```

---

# ASSIGNMENT 11: Data Analysis with Pandas

### a) Problem Definition:
1. Reading Data:
   - Read .csv or .xlsx files using pd.read_csv() or pd.read_excel().
   - Display column headers, dataset shape, and summary info.
2. Data Cleaning:
   - Handle missing values using fillna() and dropna().
   - Convert data types where necessary.
3. Data Filtering and Aggregation:
   - Filter data based on conditions (e.g., select rows with marks > 75).
   - Use groupby() and agg() to summarize data.

### b) Algorithm:
- Load data into `pd.DataFrame`.
- Detect missing values via `.isnull().sum()`.
- Impute missing marks using column mean.
- Group by department to calculate count and average score.

### c) Program:
```python
import pandas as pd

def main():
    data = {
        "Roll": [101, 102, 103, 104, 105],
        "Name": ["Aman", "Priya", "Rahul", "Sneha", "Karan"],
        "Department": ["MCA", "BTech", "MCA", "BTech", "MCA"],
        "Marks": [85, None, 92, 70, 78]
    }
    df = pd.DataFrame(data)
    print("--- 1. Initial Data ---\n", df)

    print("\n--- 2. Missing Value Imputation ---")
    df_clean = df.fillna({"Marks": df["Marks"].mean()})
    print(df_clean)

    print("\n--- 3. Filter Marks > 75 ---")
    print(df_clean[df_clean["Marks"] > 75])

    print("\n--- 4. Department Summary ---")
    print(df_clean.groupby("Department")["Marks"].agg(["count", "mean", "max"]))

if __name__ == "__main__":
    main()
```

### d) Output:
```text
--- 1. Initial Data ---
    Roll   Name Department  Marks
0   101   Aman        MCA   85.0
1   102  Priya      BTech    NaN
2   103  Rahul        MCA   92.0
3   104  Sneha      BTech   70.0
4   105  Karan        MCA   78.0

--- 2. Missing Value Imputation ---
    Roll   Name Department  Marks
0   101   Aman        MCA  85.00
1   102  Priya      BTech  81.25
2   103  Rahul        MCA  92.00
3   104  Sneha      BTech  70.00
4   105  Karan        MCA  78.00

--- 3. Filter Marks > 75 ---
    Roll   Name Department  Marks
0   101   Aman        MCA  85.00
1   102  Priya      BTech  81.25
2   103  Rahul        MCA  92.00
4   105  Karan        MCA  78.00

--- 4. Department Summary ---
            count    mean    max
Department                      
BTech           2  75.625  81.25
MCA             3  85.000  92.00
```

---

# ASSIGNMENT 12: Data Visualization with Matplotlib & Seaborn

### a) Problem Definition:
1. Plotting Graphs:
   - Create the following plots with proper titles, legends, and labels:
     * Scatterplot
     * Line plot
     * Bar plot
     * Histogram
     * Box plot
     * Pair plot (using seaborn)
2. Styling and Subplots:
   - Customize plots with colors, legends, and markers.
   - Use subplot() to plot multiple graphs in one figure.

### b) Algorithm:
- Use `plt.subplots(2, 2)` to create multi-panel visualization.
- Plot each chart type on distinct axis.
- Save using `plt.savefig("plots_grid.png")`.

### c) Program:
```python
import os
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

OUTPUT_DIR = os.path.dirname(__file__)

def main():
    x = np.array([1, 2, 3, 4, 5])
    y = np.array([10, 24, 36, 42, 55])
    cats = ["A", "B", "C", "D"]
    vals = [20, 35, 30, 45]

    fig, axes = plt.subplots(2, 2, figsize=(8, 6))
    axes[0, 0].plot(x, y, marker="o", color="blue")
    axes[0, 0].set_title("Line Plot")
    axes[0, 1].scatter(x, y, color="red")
    axes[0, 1].set_title("Scatter Plot")
    axes[1, 0].bar(cats, vals, color="green")
    axes[1, 0].set_title("Bar Plot")
    axes[1, 1].hist(np.random.normal(50, 10, 100), bins=10, color="orange")
    axes[1, 1].set_title("Histogram")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "plots_grid.png"))
    plt.close()

    plt.figure(figsize=(5, 3))
    sns.boxplot(data=[y, [15, 20, 25, 30, 60]])
    plt.title("Box Plot")
    plt.savefig(os.path.join(OUTPUT_DIR, "boxplot.png"))
    plt.close()
    print("Charts generated: plots_grid.png and boxplot.png")

if __name__ == "__main__":
    main()
```

### d) Output:
```text
Charts generated: plots_grid.png and boxplot.png
```
*(Paste printout of `plots_grid.png` and `boxplot.png` here in assignment copy)*

---

# ASSIGNMENT 13: Case Study – Student Academic Records

### a) Problem Definition:
### Problem Statement
You are provided with a dataset containing student academic records. Each record includes:
- Student ID, Name, Gender, Subject scores (Math, Science, English, History), Overall attendance percentage.

1. Data Reading and Preprocessing:
   - Load the dataset using pandas.read_csv().
   - Display top 5 and bottom 5 records.
   - Handle missing data if any (e.g., missing subject scores or attendance).
2. Exploratory Data Analysis:
   - Calculate average score per subject.
   - Identify top 5 students with the highest total scores.
   - Group students by gender and show average marks using groupby().
3. Data Visualization:
   - Create the following plots:
     * Bar chart: Average marks per subject.
     * Box plot: Distribution of marks in each subject.
     * Histogram: Frequency distribution of attendance.
     * Line plot: Academic trend of one student across subjects.
   - Create a new column Result (Pass/Fail) based on total score criteria (e.g., >=40% in all subjects).

### b) Algorithm:
1. Load dataset into DataFrame.
2. Compute column-wise mean using `df[subjects].mean()`.
3. Compute total score with `.sum(axis=1)`.
4. Apply lambda validation across rows for Pass/Fail classification.
5. Export bar plot to `subject_averages.png`.

### c) Program:
```python
import os
import pandas as pd
import matplotlib.pyplot as plt

OUTPUT_DIR = os.path.dirname(__file__)

def main():
    data = {
        "StudentID": [1, 2, 3, 4, 5, 6],
        "Name": ["Aman", "Riya", "Sneha", "Kunal", "Pooja", "Vikram"],
        "Gender": ["M", "F", "F", "M", "F", "M"],
        "Math": [85, 78, 92, 45, 88, 38],
        "Science": [90, 82, 85, 50, 79, 42],
        "English": [88, 85, 90, 60, 84, 55],
        "History": [75, 80, 88, 55, 91, 40],
        "Attendance": [92, 95, 98, 70, 85, 65]
    }
    df = pd.DataFrame(data)
    subjects = ["Math", "Science", "English", "History"]

    print("Average Score per subject:\n", df[subjects].mean())
    df["Total"] = df[subjects].sum(axis=1)
    print("\nTop 3 Students:\n", df.sort_values(by="Total", ascending=False)[["Name", "Total"]].head(3))

    print("\nAverage Marks by Gender:\n", df.groupby("Gender")[subjects].mean())

    df["Result"] = df[subjects].apply(lambda row: "Pass" if all(m >= 40 for m in row) else "Fail", axis=1)
    print("\nStudent Results:\n", df[["Name", "Total", "Attendance", "Result"]])

    plt.figure(figsize=(6, 4))
    plt.bar(subjects, df[subjects].mean(), color="skyblue")
    plt.title("Average Marks per Subject")
    plt.ylabel("Marks")
    plt.savefig(os.path.join(OUTPUT_DIR, "subject_averages.png"))
    plt.close()
    print("\nSaved chart: subject_averages.png")

if __name__ == "__main__":
    main()
```

### d) Output:
```text
Average Score per subject:
 Math       71.000000
Science    71.333333
English    77.000000
History    71.500000
dtype: float64

Top 3 Students:
    Name  Total
2  Sneha    355
4  Pooja    342
0   Aman    338

Average Marks by Gender:
        Math    Science    English    History
Gender                                       
F       86.0  82.000000  86.333333  86.333333
M       56.0  60.666667  67.666667  56.666667

Student Results:
     Name  Total  Attendance Result
0    Aman    338          92   Pass
1    Riya    325          95   Pass
2   Sneha    355          98   Pass
3   Kunal    210          70   Pass
4   Pooja    342          85   Pass
5  Vikram    175          65   Fail

Saved chart: subject_averages.png
```
*(Paste printout of `subject_averages.png` here in assignment copy)*

---

# ASSIGNMENT 14: Case Study – COVID-19 Impact Analysis

### a) Problem Definition:
### Problem Statement
You are working as a data analyst to study the impact of COVID-19 across Indian states. The dataset contains:
- State, Date, Confirmed cases, Recovered cases, Deaths, Active cases.

1. Load and Understand the Data:
   - Read the dataset from a .csv file using pd.read_csv().
   - Parse the Date column as a datetime object.
2. Data Cleaning:
   - Handle missing or inconsistent entries.
   - Remove duplicates and check for data types.
3. Time Series and Aggregation:
   - Show total confirmed, recovered, and deaths state-wise.
   - Use groupby() on State to find:
     * Highest and lowest impacted states.
     * Daily trends in confirmed cases.
4. Visualization:
   - Line plot: Total confirmed cases trend over time for top 3 states.
   - Bar chart: State-wise total recovered cases.
   - Pie chart: Proportion of deaths across top 5 states.
   - Scatter plot: Daily new cases vs daily recovered.

### b) Algorithm:
1. Parse date with `pd.to_datetime(df['Date'])`.
2. Group by `State` and aggregate totals using `.sum()`.
3. Use `idxmax()` on Confirmed cases to identify most impacted region.
4. Plot bar chart with `matplotlib.pyplot` and save image.

### c) Program:
```python
import os
import pandas as pd
import matplotlib.pyplot as plt

OUTPUT_DIR = os.path.dirname(__file__)

def main():
    data = {
        "State": ["Maharashtra", "Kerala", "Karnataka", "Tamil Nadu", "Delhi", "Maharashtra", "Kerala", "Karnataka"],
        "Date": ["2021-05-01", "2021-05-01", "2021-05-01", "2021-05-01", "2021-05-01", "2021-05-02", "2021-05-02", "2021-05-02"],
        "Confirmed": [60000, 35000, 40000, 20000, 25000, 62000, 37000, 42000],
        "Recovered": [55000, 30000, 35000, 18000, 24000, 58000, 32000, 38000],
        "Deaths": [800, 120, 300, 150, 250, 850, 130, 320],
        "Active": [4200, 4880, 4700, 1850, 750, 3150, 4870, 3680]
    }
    df = pd.DataFrame(data)
    df["Date"] = pd.to_datetime(df["Date"])

    print("--- State-wise Totals ---")
    state_summary = df.groupby("State")[["Confirmed", "Recovered", "Deaths"]].sum()
    print(state_summary)
    print("\nHighest impacted state:", state_summary["Confirmed"].idxmax())

    plt.figure(figsize=(7, 4))
    plt.bar(state_summary.index, state_summary["Recovered"], color="teal")
    plt.title("State-wise Total Recovered Cases")
    plt.xlabel("State")
    plt.ylabel("Recovered Cases")
    plt.xticks(rotation=20)
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, "covid_recovered.png"))
    plt.close()
    print("Saved chart: covid_recovered.png")

if __name__ == "__main__":
    main()
```

### d) Output:
```text
--- State-wise Totals ---
             Confirmed  Recovered  Deaths
State                                    
Delhi            25000      24000     250
Karnataka        82000      73000     620
Kerala           72000      62000     250
Maharashtra     122000     113000    1650
Tamil Nadu       20000      18000     150

Highest impacted state: Maharashtra
Saved chart: covid_recovered.png
```
*(Paste printout of `covid_recovered.png` here in assignment copy)*
