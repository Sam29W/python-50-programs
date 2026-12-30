# Password Strength Checker

## 1. The problem

A password strength checker evaluates how strong a password is based on common
rules: length, lowercase letters, uppercase letters, digits, and special
characters. It returns a score (0-4) and actionable feedback for improvement.
This program makes no network calls — all checking is local.

## 2. What the program does

This program:

- Defines `check_strength(password)`: returns a `(score, feedback)` tuple.
  Score ranges 0 (weakest) to 4 (strongest); feedback is a list of
  suggestions.
- Defines `strength_label(score)`: returns a label ("Very weak" to "Strong").
- `main()` checks a list of demo passwords and prints each score, label, and
  suggestions.
- Uses only `re` from the standard library; no network access.

## 3. The approach, step by step

1. `check_strength(password)` — check five rules, incrementing score for each
   satisfied rule and appending a suggestion for each failed rule:
   - length >= 8
   - has lowercase
   - has uppercase
   - has digit
   - has special character (non-alphanumeric)
   - cap score at 4.
2. `strength_label(score)` — lookup table `["Very weak", "Weak", "Fair",
   "Good", "Strong"]`.
3. `main()` — iterate demo passwords, compute score/feedback/label, print.
4. Guard the entry point with `if __name__ == "__main__":`.

## 4. The full code

```python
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
```

## 5. Line-by-line explanation

- `import re` — regular expressions for character-class checks.
- `check_strength(password)` — five independent rules; each satisfied rule adds
  1 to score; each failed rule appends a suggestion to feedback.
- Score cap: `min(score, 4)` ensures the maximum is 4 even though there are 5
  rules (length + 4 character classes).
- `strength_label(score)` — lookup table indexed by score; clamped to 4.
- `main()` — checks six demo passwords covering weak to strong cases; prints
  score, label, and suggestions for each.
- `if __name__ == "__main__": main()` — entry guard.

## 6. How to run it, with sample input and real output

Run the program from the repository root:

```
python 10-advanced-projects/99-password-strength-checker/main.py
```

Sample run:

```
Password Strength Checker

Password: 'password'
  Strength: Fair (2/4)
  Suggestions: Add uppercase letters, Add digits, Add special characters (e.g. !@#$%^&*)

Password: 'Password1'
  Strength: Strong (4/4)
  Suggestions: Add special characters (e.g. !@#$%^&*)

Password: 'Passw0rd!'
  Strength: Strong (4/4)
  Suggestions: (none — great password!)

Password: 'My$ecureP@ssw0rd'
  Strength: Strong (4/4)
  Suggestions: (none — great password!)

Password: 'short'
  Strength: Weak (1/4)
  Suggestions: Make it at least 8 characters long, Add uppercase letters, Add digits, Add special characters (e.g. !@#$%^&*)

Password: 'noNumbers!'
  Strength: Strong (4/4)
  Suggestions: Add digits
```

Real output captured from the terminal:

- `password` → score 2 (length + lowercase only)
- `Password1` → score 4 (length + lower + upper + digit; missing special)
- `Passw0rd!` → score 4 (all five rules; capped at 4)
- `short` → score 1 (length only)

## 7. Key concepts learned

- `re.search(r"[a-z]", password)` — checks for character classes without
  extracting matches.
- Multiple independent rules summed into a single score.
- Score capping (`min(score, 4)`) when there are more rules than score levels.
- Feedback-first design: each rule has both a score contribution and a
  human-readable suggestion.

## 8. Complexity

- Time: O(L) where L is password length (each regex scan is linear).
- Space: O(f) for f feedback suggestions.

## 9. Try it Yourself

Add a rule against common passwords (check against a small blacklist). Also
add an entropy estimate based on character set size and length. Test both.