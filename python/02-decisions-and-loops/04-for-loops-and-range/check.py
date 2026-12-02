"""Checks your work for Unit 2, Lesson 04.

Usage:
    python check.py               # check your work
    python check.py --solutions   # check the reference solutions
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, number_after  # noqa: E402

checker = Checker(__file__)

checker.section("Mini practices")
ex = checker.load("exercises")
checker.check_value("Mini practice 1", ex, "total", 55,
                    "range(1, 11) gives 1 to 10 (it stops BEFORE 11).")
checker.check_value("Mini practice 2", ex, "even_total", 110, "Try range(2, 21, 2).")
checker.check_value("Mini practice 3", ex, "factorial", 720,
                    "Start at 1 and use *= with range(1, 7).")
checker.check_value("Mini practice 4", ex, "vowel_count", 5,
                    'Inside the loop, try: if letter in "aeiou":')
checker.check_value("Mini practice 5", ex, "reversed_word", "desserts",
                    "Try reversed_word = letter + reversed_word inside the loop.")
checker.check_value("Mini practice 6", ex, "count_3_or_5", 47,
                    "Use range(1, 101) and number % 3 == 0 or number % 5 == 0.")
checker.check_value("Mini practice 7", ex, "digit_sum", 10, "Add int(digit) for each digit.")
checker.check_value("Mini practice 8", ex, "capitals", 4, "Try letter.isupper().")

checker.section("Larger practice: Password checker")

# password -> (length, upper, lower, digits, symbols, score, strength)
CASES = [
    ("Hello2you!", (10, 1, 7, 1, 1, 5, "Strong")),
    ("abc", (3, 0, 3, 0, 0, 1, "Weak")),
    ("PASSWORD", (8, 8, 0, 0, 0, 2, "Weak")),
    ("password1", (9, 0, 8, 1, 0, 3, "Medium")),
    ("aB3!", (4, 1, 1, 1, 1, 4, "Medium")),
    ("Pass word 1", (11, 1, 7, 1, 2, 5, "Strong")),
    ("  Ab1  ", (7, 1, 1, 1, 4, 4, "Medium")),
]

LABELS = ["Length:", "Uppercase letters:", "Lowercase letters:", "Digits:", "Symbols:"]

for password, (*counts, score, strength) in CASES:
    def output(password=password):
        return checker.run("practice", [password])

    checker.section(f"Password {password!r}")
    for label, count in zip(LABELS, counts):
        checker.check(f"{label} {count}",
                      lambda o=output, lab=label, c=count: number_after(o(), lab) == c,
                      "Don't strip the password: spaces are symbols. Check your if/elif chain.")
    checker.check(f"Score: {score}/5",
                  lambda o=output, s=score: f"Score: {s}/5" in o(),
                  "One point each for: 8+ characters, an uppercase, a lowercase, a digit, a symbol.")
    checker.check(f"Strength: {strength}",
                  lambda o=output, s=strength: f"Strength: {s}" in o(),
                  "5 points is Strong, 3 or 4 is Medium, 0 to 2 is Weak.")

sys.exit(checker.finish())
