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
        if self.marks >= 80:
            grade = "A"
        elif self.marks >= 60:
            grade = "B"
        elif self.marks >= 40:
            grade = "C"
        else:
            grade = "F"
        print(f"Grade for {self.name}: {grade}")

def main():
    s1 = Student("Aman", 101, 75)
    s2 = Student("Riya", 102, 88)

    print("Student 1 details:")
    s1.display()
    s1.print_grade()

    print("\nStudent 2 details:")
    s2.display()
    s2.print_grade()

    print("\nUpdating Aman's marks to 92...")
    s1.update_marks(92)
    s1.display()
    s1.print_grade()

    print("\nModifying name attribute directly...")
    s1.name = "Aman Kumar"
    print("Updated Name:", s1.name)

    print("\nDeleting 'marks' attribute from s2...")
    del s2.marks
    print("Does s2 have marks?:", hasattr(s2, "marks"))

    print("\nDeleting s1 object...")
    del s1
    try:
        print(s1)
    except NameError:
        print("s1 object deleted successfully!")

if __name__ == "__main__":
    main()
