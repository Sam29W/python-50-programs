"""Temperature converter.

Converts a temperature between Celsius and Fahrenheit based on user choice.

The program asks the user which conversion they want, reads a temperature
value, performs the conversion, and prints the result. Invalid menu choices
and non-numeric temperatures are handled with friendly error messages.
"""

FAHRENHEIT_OFFSET = 32
CELSIUS_SCALE = 9.0 / 5.0
FAHRENHEIT_SCALE = 5.0 / 9.0


def celsius_to_fahrenheit(celsius):
    """Convert a temperature from Celsius to Fahrenheit."""
    return celsius * CELSIUS_SCALE + FAHRENHEIT_OFFSET


def fahrenheit_to_celsius(fahrenheit):
    """Convert a temperature from Fahrenheit to Celsius."""
    return (fahrenheit - FAHRENHEIT_OFFSET) * FAHRENHEIT_SCALE


def read_temperature(prompt):
    """Prompt for a temperature value until a valid number is entered."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a numeric temperature.")


def print_menu():
    """Print the conversion menu options."""
    print("Temperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")


def main():
    """Run the temperature converter program."""
    while True:
        print_menu()
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            celsius = read_temperature("Enter temperature in Celsius: ")
            fahrenheit = celsius_to_fahrenheit(celsius)
            print(f"{celsius}°C = {fahrenheit:.2f}°F\n")
        elif choice == "2":
            fahrenheit = read_temperature("Enter temperature in Fahrenheit: ")
            celsius = fahrenheit_to_celsius(fahrenheit)
            print(f"{fahrenheit}°F = {celsius:.2f}°C\n")
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.\n")


if __name__ == "__main__":
    main()
