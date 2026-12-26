"""Student record class.

Models a student with a name, ID, and a list of grades, and computes the
average grade.

The Student class stores a student's name and ID, allows adding grades,
and provides a method to compute the average grade. The main program
demonstrates the class with user input and invalid-input handling.
"""


class Student:
    """A student record with a name, ID, and list of grades."""

    def __init__(self, name, student_id):
        """Initialize the student with a name, ID, and empty grades list."""
        self.name = name
        self.student_id = student_id
        self.grades = []

    def add_grade(self, grade):
        """Add a grade to the student's record if it is between 0 and 100.

        Returns True if the grade was added, False otherwise.
        """
        if 0 <= grade <= 100:
            self.grades.append(grade)
            return True
        print("Grade must be between 0 and 100.")
        return False

    def average_grade(self):
        """Return the average of the student's grades, or None if no grades."""
        if not self.grades:
            return None
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        """Return a readable summary of the student record."""
        avg = self.average_grade()
        avg_str = f"{avg:.2f}" if avg is not None else "N/A"
        return f"Student: {self.name} (ID: {self.student_id}), Average grade: {avg_str}"


def read_float(prompt):
    """Prompt for a number until a valid float is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return float(line)
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """Run the student record demonstration."""
    print("Student Record Class")

    name = input("Enter the student's name: ").strip()
    if name == "":
        print("Name cannot be empty. Using 'Unknown'.")
        name = "Unknown"

    student_id = input("Enter the student's ID: ").strip()
    if student_id == "":
        print("ID cannot be empty. Using '000'.")
        student_id = "000"

    student = Student(name, student_id)

    while True:
        print("\n1. Add a grade\n2. View average\n3. View record\n4. Exit")
        try:
            choice = input("Choose an option (1-4): ").strip()
        except EOFError:
            print("Input ended. Goodbye!")
            return

        if choice == "1":
            grade = read_float("Enter a grade (0-100): ")
            if grade is None:
                print("Input ended. Goodbye!")
                return
            if student.add_grade(grade):
                print(f"Added grade {grade:.2f}.")
        elif choice == "2":
            avg = student.average_grade()
            if avg is None:
                print("No grades recorded yet.")
            else:
                print(f"Average grade: {avg:.2f}")
        elif choice == "3":
            print(student)
        elif choice == "4":
            print(student)
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
