"""Age in days converter.

Converts a person's age in years into an approximate number of days.

The program reads an age in years, validates it, multiplies by 365, and
prints the result. It notes that the result is approximate and does not
account for leap years.
"""

DAYS_PER_YEAR = 365


def read_age(prompt):
    """Prompt for an age until a valid non-negative number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            age = float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric age.")
            continue
        if age < 0:
            print("Age cannot be negative. Please try again.")
            continue
        return age


def age_in_days(age_years):
    """Return the approximate number of days for the given age in years."""
    return age_years * DAYS_PER_YEAR


def main():
    """Run the age in days converter program."""
    print("Age in Days Converter")

    age = read_age("Enter your age in years: ")
    if age is None:
        print("Input ended. Goodbye!")
        return

    days = age_in_days(age)
    print(f"{age} years is approximately {days:.0f} days.")
    print("(This does not account for leap years.)")


if __name__ == "__main__":
    main()
