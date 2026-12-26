"""Tip and split bill calculator.

Computes the tip, total bill, and per-person share.

The program reads the bill amount and the tip percentage, computes the tip
amount and the total, then asks how many people are splitting the bill and
prints the per-person share. Invalid input (negative bill, negative tip
percentage, zero or negative people) is handled gracefully.
"""


def read_non_negative_float(prompt):
    """Prompt for a non-negative number until a valid one is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            value = float(line)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if value < 0:
            print("Value cannot be negative. Please try again.")
            continue
        return value


def read_positive_integer(prompt):
    """Prompt for a positive integer until a valid one is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            value = int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue
        if value <= 0:
            print("Value must be positive. Please try again.")
            continue
        return value


def main():
    """Run the tip and split bill calculator program."""
    print("Tip and Split Bill Calculator")

    bill = read_non_negative_float("Enter the bill amount: ")
    if bill is None:
        print("Input ended. Goodbye!")
        return

    tip_percent = read_non_negative_float("Enter the tip percentage: ")
    if tip_percent is None:
        print("Input ended. Goodbye!")
        return

    people = read_positive_integer("Enter the number of people: ")
    if people is None:
        print("Input ended. Goodbye!")
        return

    tip_amount = bill * (tip_percent / 100)
    total = bill + tip_amount
    per_person = total / people

    print(f"Tip amount: {tip_amount:.2f}")
    print(f"Total bill: {total:.2f}")
    print(f"Per person ({people} people): {per_person:.2f}")


if __name__ == "__main__":
    main()
