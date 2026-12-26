"""Circle area and circumference calculator.

Computes the area and circumference of a circle from its radius.

The program reads a radius from the user, validates that it is a non-negative
number, then prints the area and circumference using the math constant pi.
"""

PI = 3.141592653589793


def read_radius(prompt):
    """Prompt for a radius until a valid non-negative number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            radius = float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric radius.")
            continue
        if radius < 0:
            print("Radius cannot be negative. Please try again.")
            continue
        return radius


def circle_area(radius):
    """Return the area of a circle with the given radius."""
    return PI * radius * radius


def circle_circumference(radius):
    """Return the circumference of a circle with the given radius."""
    return 2 * PI * radius


def main():
    """Run the circle area and circumference program."""
    print("Circle Area and Circumference Calculator")

    radius = read_radius("Enter the radius of the circle: ")
    if radius is None:
        print("Input ended. Goodbye!")
        return

    area = circle_area(radius)
    circumference = circle_circumference(radius)

    print(f"Radius: {radius}")
    print(f"Area: {area:.2f}")
    print(f"Circumference: {circumference:.2f}")


if __name__ == "__main__":
    main()
