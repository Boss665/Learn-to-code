"""Checks your work for Lesson 03.

Usage:
    python check.py               # check your work
    python check.py --solutions   # check the reference solutions
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker  # noqa: E402

checker = Checker(__file__)

checker.section("Mini practices")
ex = checker.load("exercises")
checker.check_value("Mini practice 1", ex, "first_letter", "P", "Index 0 is the first character.")
checker.check_value("Mini practice 2", ex, "last_letter", "n", "Index -1 is the last character.")
checker.check_value("Mini practice 3", ex, "first_three", "Pyt", "Try word[:3].")
checker.check_value("Mini practice 4", ex, "shouting", "PYTHON", "Try the .upper() method.")
checker.check_value("Mini practice 5", ex, "backwards", "nohtyP", "Try a slice with a step of -1.")
checker.check_value("Mini practice 6", ex, "tidy", "hello there", "Try the .strip() method.")
checker.check_value("Mini practice 7", ex, "dog_sentence", "I like dogs and dogs like me",
                    "Try the .replace() method.")
checker.check_value("Mini practice 8", ex, "e_count", 3, "Try the .count() method.")
checker.check_value("Mini practice 9", ex, "has_like", True, 'Try "like" in sentence.')
checker.check_value("Mini practice 10", ex, "price_tag", "Price: $4.50",
                    "Try a format spec: {price:.2f}")

checker.section("Larger practice: Username generator")

# (typed inputs, expected lines)
CASES = [
    (("  grace ", "HOPPER", "1906"),
     ["Full name: Grace Hopper", "Initials: G.H.", "Username: grahopper06", "11 letters"]),
    (("alan", "  turing  ", "1912"),
     ["Full name: Alan Turing", "Initials: A.T.", "Username: alaturing12", "10 letters"]),
]

for inputs, expected_lines in CASES:
    typed = ", ".join(repr(text) for text in inputs)
    for expected in expected_lines:
        checker.check(
            f"Prints '{expected}' when the user types {typed}",
            lambda i=inputs, e=expected: e in checker.run("practice", i),
            "Check the requirements — and remember to .strip() the answers.",
        )

sys.exit(checker.finish())
