"""Password strength checker.

Checks a password against common strength rules (length, uppercase, lowercase,
digits, special characters) and returns a score (0-4) with feedback. Pure
standard library — no network calls are made to check passwords.
"""

import re


def check_strength(password):
    """Return a (score, feedback) tuple for `password`.

    Score: 0 (weakest) to 4 (strongest).
    feedback: list of human-readable suggestions.
    """
    feedback = []
    score = 0

    length = len(password)
    if length >= 8:
        score += 1
    else:
        feedback.append("Make it at least 8 characters long")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add digits")

    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters (e.g. !@#$%^&*)")

    score = min(score, 4)
    return score, feedback


def strength_label(score):
    """Return a label for a score."""
    labels = ["Very weak", "Weak", "Fair", "Good", "Strong"]
    return labels[min(score, 4)]


def main():
    """Run the password strength checker demo."""
    print("Password Strength Checker")

    passwords = [
        "password",
        "Password1",
        "Passw0rd!",
        "My$ecureP@ssw0rd",
        "short",
        "noNumbers!",
    ]

    for pwd in passwords:
        score, feedback = check_strength(pwd)
        label = strength_label(score)
        print(f"\nPassword: {pwd!r}")
        print(f"  Strength: {label} ({score}/4)")
        if feedback:
            print(f"  Suggestions: {', '.join(feedback)}")
        else:
            print(f"  Suggestions: (none — great password!)")


if __name__ == "__main__":
    main()