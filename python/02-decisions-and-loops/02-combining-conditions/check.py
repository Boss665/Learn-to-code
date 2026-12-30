"""Checks your work for Unit 2, Lesson 02.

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
checker.check_value("Mini practice 1", ex, "can_see_film", False,
                    "They have a ticket, but 15 is not at least 18.")
checker.check_value("Mini practice 2", ex, "is_teen", True, "Try 13 <= age <= 19")
checker.check_value("Mini practice 3", ex, "is_weekend", False,
                    'Each side of or needs its own ==: day == "Saturday" or day == "Sunday"')
checker.check_value("Mini practice 4", ex, "needs_coat", True, "Use or.")
checker.check_value("Mini practice 5", ex, "picnic_weather", False, "Use not and and.")
checker.check_value("Mini practice 6 (1900)", ex, "leap_a", False,
                    "1900 divides by 4 and by 100, but not by 400, so it is NOT a leap year.")
checker.check_value("Mini practice 6 (2000)", ex, "leap_b", True,
                    "2000 divides by 400, so it IS a leap year.")
checker.check_value("Mini practice 6 (2024)", ex, "leap_c", True,
                    "2024 divides by 4 but not by 100, so it IS a leap year.")
checker.check_value("Mini practice 7", ex, "plan", "Back to work.",
                    'Each side of or needs a full comparison: day == "Sunday"')
checker.check_value("Mini practice 8", ex, "greeting", "Hello, stranger!",
                    "An empty string counts as False in an if.")

checker.section("Larger practice: Cinema tickets")

# (age, student card answer, day) -> expected price
CASES = [
    (("2", "no", "Monday"), 0),
    (("2", "yes", "Tuesday"), 0),
    (("3", "no", "Wednesday"), 6),
    (("12", "no", "Tuesday"), 4),
    (("13", "no", "Friday"), 12),
    (("20", "yes", "Friday"), 8),
    (("20", "Y", "  tuesday "), 6),
    (("30", "nope", "TUESDAY"), 10),
    (("64", "no", "Sunday"), 12),
    (("65", "no", "Tuesday"), 5),
    (("70", "yes", "Monday"), 7),
]

for inputs, price in CASES:
    typed = ", ".join(repr(text) for text in inputs)
    checker.check(
        f"Price is ${price} when the user types {typed}",
        lambda i=inputs, p=price: number_after(checker.run("practice", i), "Ticket price:") == p,
        "Check the order of your rules, and remember to clean the answers.",
    )

sys.exit(checker.finish())
