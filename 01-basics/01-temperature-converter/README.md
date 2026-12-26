# Temperature Converter

## 1. The problem

We often need to convert a temperature between Celsius and Fahrenheit, but
doing the math by hand is easy to get wrong. The formulas are:

- Celsius to Fahrenheit: `°F = (°C × 9/5) + 32`
- Fahrenheit to Celsius: `°C = (°F − 32) × 5/9`

A beginner needs a small, menu-driven program that does these conversions
and keeps asking until the user chooses to exit.

## 2. What the program does

This program displays a menu with three options:

1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit

The user picks an option, enters a temperature, and the program prints the
converted value. If the user types something that is not a number for the
temperature, the program asks again instead of crashing. If the user picks
an invalid menu option, the program prints a friendly message and shows the
menu again. The program keeps running until the user chooses option 3.

## 3. The approach, step by step

1. Define two conversion constants: the Fahrenheit offset (32) and the
   Celsius/Fahrenheit scale factors (9/5 and 5/9).
2. Write `celsius_to_fahrenheit(celsius)` which returns `(celsius × 9/5) + 32`.
3. Write `fahrenheit_to_celsius(fahrenheit)` which returns `(fahrenheit − 32) × 5/9`.
4. Write `read_temperature(prompt)` which keeps asking until the user enters
   a valid number, catching `ValueError` for non-numeric input.
5. Write `print_menu()` to display the three options.
6. In `main()`, loop forever: print the menu, read the choice, call the
   matching conversion, print the result, and break out of the loop when
   the user picks "3" (Exit).
7. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `FAHRENHEIT_OFFSET = 32` — the offset between the two scales.
- `CELSIUS_SCALE = 9.0 / 5.0` — the multiplier used when going Celsius → Fahrenheit.
- `FAHRENHEIT_SCALE = 5.0 / 9.0` — the multiplier used when going Fahrenheit → Celsius.
- `celsius_to_fahrenheit(celsius)` — applies `°F = (°C × 9/5) + 32` and returns the result.
- `fahrenheit_to_celsius(fahrenheit)` — applies `°C = (°F − 32) × 5/9` and returns the result.
- `read_temperature(prompt)` — loops until `float(input(...))` succeeds; on `ValueError` it prints a message and asks again.
- `print_menu()` — prints the three menu options.
- `main()` — the main loop. Shows the menu, reads the user's choice, and:
  - choice `"1"`: reads a Celsius temperature, converts to Fahrenheit, prints the result.
  - choice `"2"`: reads a Fahrenheit temperature, converts to Celsius, prints the result.
  - choice `"3"`: prints "Goodbye!" and breaks the loop.
  - anything else: prints an invalid-choice message and loops again.
- `if __name__ == "__main__": main()` — runs `main()` only when this file is executed directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 01-basics/01-temperature-converter/main.py
```

Sample run (user input shown in **bold**):

```
Temperature Converter
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Choose an option (1-3): 1
Enter temperature in Celsius: 100
100.0°C = 212.00°F

Temperature Converter
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Choose an option (1-3): 2
Enter temperature in Fahrenheit: 212
212.0°F = 100.00°C

Temperature Converter
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Choose an option (1-3): xyz
Invalid choice. Please select 1, 2, or 3.

Temperature Converter
1. Celsius to Fahrenheit
2. Fahrenheit to Celsius
3. Exit
Choose an option (1-3): 3
Goodbye!
```

Real output captured from the terminal:

- `100` °C → `212.00` °F
- `212` °F → `100.00` °C
- `xyz` as a menu choice → `Invalid choice. Please select 1, 2, or 3.`
- `3` → `Goodbye!` and the program ends.

Invalid temperature input is also handled — entering `abc` when asked for a
temperature produces `Invalid input. Please enter a numeric temperature.` and
asks again.

## 7. Key concepts learned

- `input()` and `float()` for reading user data.
- `try`/`except ValueError` for handling invalid (non-numeric) input.
- `while True` loops with `break` to keep a program running until the user exits.
- Functions with docstrings, named constants, and f-string formatting.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Add a third conversion option: Kelvin to Celsius (`°C = K − 273.15`). Add it
to the menu, write a `kelvin_to_celsius()` function, handle invalid Kelvin
values (below absolute zero), and test it with `300` (should give about
`26.85` °C).
