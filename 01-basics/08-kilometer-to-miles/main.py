"""Kilometer to miles converter.

Converts a distance in kilometers to miles.

The program reads a distance in kilometers, validates it, multiplies by the
conversion factor, and prints the result in miles.
"""

KILOMETERS_PER_MILE = 1.60934


def read_distance(prompt):
    """Prompt for a distance until a valid non-negative number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            distance = float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric distance.")
            continue
        if distance < 0:
            print("Distance cannot be negative. Please try again.")
            continue
        return distance


def kilometers_to_miles(kilometers):
    """Convert a distance from kilometers to miles."""
    return kilometers / KILOMETERS_PER_MILE


def main():
    """Run the kilometer to miles converter program."""
    print("Kilometer to Miles Converter")

    kilometers = read_distance("Enter distance in kilometers: ")
    if kilometers is None:
        print("Input ended. Goodbye!")
        return

    miles = kilometers_to_miles(kilometers)
    print(f"{kilometers} kilometers = {miles:.2f} miles")


if __name__ == "__main__":
    main()
