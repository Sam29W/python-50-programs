"""Simple calculator.

Performs basic arithmetic (+, -, *, /) on two numbers entered by the user.

The program reads two numbers and an operator, performs the operation, and
prints the result. Invalid operators, non-numeric input, and division by
zero are all handled with friendly error messages.
"""


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return the quotient of a divided by b.

    Raises:
        ZeroDivisionError: if b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b


def read_input(prompt):
    """Read a line of input, returning None when input ends (e.g. piped input)."""
    try:
        return input(prompt)
    except EOFError:
        return None


def read_number(prompt):
    """Prompt for a number until a valid numeric value is entered."""
    while True:
        line = read_input(prompt)
        if line is None:
            return None
        try:
            return float(line)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def read_operator():
    """Prompt for an operator until one of +, -, *, / is entered."""
    valid_operators = ("+", "-", "*", "/")
    while True:
        line = read_input("Enter operator (+, -, *, /): ")
        if line is None:
            return None
        operator = line.strip()
        if operator in valid_operators:
            return operator
        print("Invalid operator. Please choose from +, -, *, /.")


def calculate(a, operator, b):
    """Apply the operator to a and b and return the result."""
    operations = {
        "+": add,
        "-": subtract,
        "*": multiply,
        "/": divide,
    }
    return operations[operator](a, b)


def main():
    """Run the simple calculator program."""
    print("Simple Calculator")
    print("Enter two numbers and an operator (+, -, *, /).")

    a = read_number("Enter first number: ")
    if a is None:
        print("Input ended. Goodbye!")
        return

    operator = read_operator()
    if operator is None:
        print("Input ended. Goodbye!")
        return

    b = read_number("Enter second number: ")
    if b is None:
        print("Input ended. Goodbye!")
        return

    try:
        result = calculate(a, operator, b)
    except ZeroDivisionError as error:
        print(f"Error: {error}")
        return

    print(f"{a} {operator} {b} = {result}")


if __name__ == "__main__":
    main()
