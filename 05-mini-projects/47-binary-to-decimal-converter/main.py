"""Binary to decimal converter.

Converts a binary number (base 2) entered by the user into decimal (base 10).

The program reads a binary string, validates that it contains only 0s and
1s, computes the decimal value using positional notation, and prints the
result.
"""


def read_binary(prompt):
    """Prompt for a binary string until a valid one is entered."""
    while True:
        try:
            text = input(prompt)
        except EOFError:
            return None
        text = text.strip()
        if text == "":
            print("Please enter a binary number.")
            continue
        if all(char in "01" for char in text):
            return text
        print("Invalid input. A binary number contains only 0s and 1s.")


def binary_to_decimal(binary):
    """Return the decimal value of a binary string."""
    decimal = 0
    for char in binary:
        decimal = decimal * 2 + int(char)
    return decimal


def main():
    """Run the binary to decimal converter program."""
    print("Binary to Decimal Converter")

    binary = read_binary("Enter a binary number: ")
    if binary is None:
        print("Input ended. Goodbye!")
        return

    decimal = binary_to_decimal(binary)
    print(f"Binary {binary} = Decimal {decimal}")


if __name__ == "__main__":
    main()
