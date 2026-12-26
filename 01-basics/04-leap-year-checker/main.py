"""Leap year checker.

Determines whether a year entered by the user is a leap year.

A leap year is divisible by 4, except for end-of-century years which must
also be divisible by 400. For example, 2000 was a leap year but 1900 was not.
"""


def read_year(prompt):
    """Prompt for a year until a valid positive integer is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            year = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number for the year.")
            continue
        if year <= 0:
            print("Year must be a positive number. Please try again.")
            continue
        return year


def is_leap_year(year):
    """Return True if the year is a leap year, otherwise False."""
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False


def main():
    """Run the leap year checker program."""
    print("Leap Year Checker")

    year = read_year("Enter a year: ")
    if year is None:
        print("Input ended. Goodbye!")
        return

    if is_leap_year(year):
        print(f"{year} is a leap year.")
    else:
        print(f"{year} is not a leap year.")


if __name__ == "__main__":
    main()
