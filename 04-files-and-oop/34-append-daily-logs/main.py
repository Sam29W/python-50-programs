"""Append daily logs.

Appends timestamped log entries to a file, one per run.

The program asks the user for a log message, appends it to a log file with
the current date and time, then reads the full log back and prints it. It
uses the datetime module from the standard library and handles file errors
gracefully.
"""

from datetime import datetime

LOG_FILENAME = "daily_log.txt"


def read_message(prompt):
    """Prompt for a log message until a non-empty one is entered."""
    while True:
        try:
            message = input(prompt)
        except EOFError:
            return None
        if message.strip() == "":
            print("Message cannot be empty. Please try again.")
            continue
        return message.strip()


def append_log(filename, message):
    """Append a timestamped message to the log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")


def read_log(filename):
    """Read and return the full contents of the log file."""
    with open(filename, "r", encoding="utf-8") as file:
        return file.read()


def main():
    """Run the append daily logs program."""
    print("Append Daily Logs")

    message = read_message("Enter your log message: ")
    if message is None:
        print("Input ended. Goodbye!")
        return

    try:
        append_log(LOG_FILENAME, message)
        print(f"Logged to '{LOG_FILENAME}'.")
    except OSError as error:
        print(f"Error writing to log file: {error}")
        return

    try:
        contents = read_log(LOG_FILENAME)
    except OSError as error:
        print(f"Error reading log file: {error}")
        return

    print(f"\nFull log contents ({LOG_FILENAME}):")
    print(contents, end="")


if __name__ == "__main__":
    main()
