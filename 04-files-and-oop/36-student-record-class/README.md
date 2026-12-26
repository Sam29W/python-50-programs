# Student Record Class

## 1. The problem

A student has a name, an ID, and a list of grades. A beginner needs a program
that models a student with a class, lets grades be added (only valid ones
between 0 and 100), and computes the average grade.

## 2. What the program does

This program defines a `Student` class with:

- a name, a student ID, and a list of grades,
- `add_grade(grade)` — adds a grade only if it is between 0 and 100,
- `average_grade()` — returns the average of all grades, or `None` if there
  are none yet.

The main program creates a student from user input and presents a menu to add
a grade, view the average, view the full record, or exit.

## 3. The approach, step by step

1. Write a `Student` class:
   - `__init__(self, name, student_id)` — stores name, ID, and an empty
     grades list.
   - `add_grade(self, grade)` — appends the grade if `0 <= grade <= 100`,
     otherwise prints a message and returns `False`.
   - `average_grade(self)` — returns `sum(self.grades) / len(self.grades)`,
     or `None` if the list is empty.
   - `__str__(self)` — returns a readable summary including the average.
2. Write `read_float(prompt)` which loops until the user enters a valid
   number.
3. In `main()`, read the name and ID, create a `Student`, and present a menu
   loop.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `class Student:` — defines a blueprint for student record objects.
- `self.name`, `self.student_id`, `self.grades` — instance attributes.
- `add_grade(self, grade)` — validates `0 <= grade <= 100`, appends to
  `self.grades` and returns `True`, or prints a message and returns `False`.
- `average_grade(self)` — returns `None` if there are no grades, otherwise
  `sum(self.grades) / len(self.grades)`.
- `__str__(self)` — formats the student summary, showing "N/A" when there is
  no average yet.
- `read_float(prompt)` — loops until `float(line)` succeeds; on `ValueError`
  prints a message and asks again. Returns `None` if input ends.
- `main()` — reads name and ID (with defaults for empty input), creates the
  student, and loops through a menu calling `add_grade()` and
  `average_grade()`.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 04-files-and-oop/36-student-record-class/main.py
```

Sample run (user input shown in **bold**):

```
Student Record Class
Enter the student's name: Alice
Enter the student's ID: S001

1. Add a grade
2. View average
3. View record
4. Exit
Choose an option (1-4): 1
Enter a grade (0-100): 85
Added grade 85.00.

1. Add a grade
2. View average
3. View record
4. Exit
Choose an option (1-4): 1
Enter a grade (0-100): 92
Added grade 92.00.

1. Add a grade
2. View average
3. View record
4. Exit
Choose an option (1-4): 2
Average grade: 88.50

1. Add a grade
2. View average
3. View record
4. Exit
Choose an option (1-4): 3
Student: Alice (ID: S001), Average grade: 88.50

1. Add a grade
2. View average
3. View record
4. Exit
Choose an option (1-4): 4
Student: Alice (ID: S001), Average grade: 88.50
Goodbye!
```

Real output captured from the terminal:

- `Alice`, `S001`, grades `85` and `92`, average → `Average grade: 88.50`
- Grade `150` → `Grade must be between 0 and 100.`
- Average with no grades → `No grades recorded yet.`

## 7. Key concepts learned

- Classes and objects with multiple attributes.
- Validating data inside a method (`0 <= grade <= 100`).
- `sum()` and `len()` to compute an average.
- Handling the empty-grades case with `None`.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a method `letter_grade()` that returns a letter based on the average
(for example, A for 90+, B for 80+, etc.), and add a menu option to display
it. Test with averages in each letter range.
