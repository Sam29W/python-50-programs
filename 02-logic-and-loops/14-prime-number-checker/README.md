# Prime Number Checker

## 1. The problem

A prime number is a whole number greater than 1 whose only divisors are 1 and
itself (for example, 2, 3, 5, 7, 11). Numbers like 4, 6, 8, 9, 10 are not
prime. A beginner needs a program that reads a number and reports whether it
is prime.

## 2. What the program does

This program asks the user for a whole number and prints whether it is prime.
It checks for divisibility up to the square root of the number (using
`divisor * divisor <= number`) for efficiency, skips even numbers after 2,
and handles values ≤ 1 correctly (they are not prime).

## 3. The approach, step by step

1. Write `read_integer(prompt)` which loops until the user enters a valid
   integer, catching `ValueError` for non-integer input.
2. Write `is_prime(number)`:
   - Return `False` for numbers ≤ 1.
   - Return `True` for 2.
   - Return `False` for even numbers.
   - Check odd divisors from 3 upward while `divisor * divisor <= number`;
     if any divide evenly, return `False`.
   - Otherwise return `True`.
3. In `main()`, print a header, read the number, call `is_prime()`, and print
   the result.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
"""Prime number checker.

Determines whether a whole number entered by the user is prime.

A prime number is greater than 1 and has no divisors other than 1 and itself.
The program checks divisibility up to the square root of the number for
efficiency and prints the result.
"""


def read_integer(prompt):
    """Prompt for an integer until a valid whole number is entered."""
    while True:
        try:
            line = input(prompt)
        except EOFError:
            return None
        try:
            return int(line)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def is_prime(number):
    """Return True if the number is prime, otherwise False."""
    if number <= 1:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    divisor = 3
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 2
    return True


def main():
    """Run the prime number checker program."""
    print("Prime Number Checker")

    number = read_integer("Enter a whole number: ")
    if number is None:
        print("Input ended. Goodbye!")
        return

    if is_prime(number):
        print(f"{number} is prime.")
    else:
        print(f"{number} is not prime.")


if __name__ == "__main__":
    main()
```

## 5. Line-by-line explanation

- `read_integer(prompt)` — loops until `int(line)` succeeds; on `ValueError`
  it prints a message and asks again. Returns `None` if input ends.
- `is_prime(number)` — returns `False` for `number ≤ 1`, `True` for 2,
  `False` for even numbers, then checks odd divisors from 3 up to the square
  root of the number (`divisor * divisor <= number`), returning `False` on
  the first even division and `True` if none divide evenly.
- `main()` — prints the header, reads the number (checking for `None`),
  calls `is_prime()`, and prints whether the number is prime.
- `if __name__ == "__main__": main()` — runs `main()` only when executed
  directly.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 02-logic-and-loops/14-prime-number-checker/main.py
```

Sample runs (user input shown in **bold**):

```
Prime Number Checker
Enter a whole number: 17
17 is prime.
```

```
Prime Number Checker
Enter a whole number: 20
20 is not prime.
```

Real output captured from the terminal:

- `17` → `17 is prime.`
- `2` → `2 is prime.` (smallest prime)
- `1` → `1 is not prime.` (not greater than 1)
- `0` → `0 is not prime.`
- `-7` → `-7 is not prime.`
- `15` → `15 is not prime.` (divisible by 3 and 5)
- Invalid text → `Invalid input. Please enter a whole number.`

## 7. Key concepts learned

- Modulo operator `%` for divisibility checks.
- `while` loop with a computed bound (`divisor * divisor <= number`).
- Skipping even numbers for efficiency.
- `try`/`except ValueError` for integer input validation.
- `if __name__ == "__main__":` to make the script import-safe.

## 8. Try it yourself

Print all prime numbers up to a limit the user enters. Reuse `is_prime()`
in a loop from 2 to the limit and collect the primes in a list, then print
them. Test with limit 20 (should print 2, 3, 5, 7, 11, 13, 17, 19).
