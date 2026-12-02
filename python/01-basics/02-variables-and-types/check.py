"""Checks your work for Lesson 02.

Usage:
    python check.py               # check your work
    python check.py --solutions   # check the reference solutions
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, close_to, number_after  # noqa: E402

checker = Checker(__file__)

checker.section("Mini practices")
ex = checker.load("exercises")
checker.check_value("Mini practice 1", ex, "my_number", 25, "Should be the whole number 25.")
checker.check_value("Mini practice 2", ex, "my_height", 1.75, "Should be the decimal number 1.75.")
checker.check_value("Mini practice 3", ex, "my_text", "Learning Python",
                    'Should be the string "Learning Python".')
checker.check_value("Mini practice 4", ex, "is_learning", True, "Should be True (no quotes).")
checker.check_value("Mini practice 5", ex, "slices_each", 2, "Try whole-number division: //")
checker.check_value("Mini practice 6", ex, "slices_left", 2, "Try the remainder operator: %")
checker.check_value("Mini practice 7", ex, "full_name", "Grace Hopper",
                    "Join with +, and don't forget the space.")
checker.check_value("Mini practice 8", ex, "sentence", "Grace Hopper was born in 1906",
                    'Try f"{full_name} was born in ..."')
checker.check_value("Mini practice 9", ex, "total", 52, "Convert with int() before adding.")
checker.check_value("Mini practice 10", ex, "is_bigger", True, "Use the > operator.")

checker.section("Larger practice: Tip calculator")

# (bill, tip %, people) -> (tip, total, each)
CASES = [
    (("50", "20", "4"), (10, 60, 15)),
    (("80.50", "15", "3"), (12.075, 92.575, 30.858)),
]

for inputs, (tip, total, each) in CASES:
    typed = ", ".join(inputs)

    def output(inputs=inputs):
        return checker.run("practice", inputs)

    checker.check(f"Tip is right when the user types {typed}",
                  lambda o=output, t=tip: close_to(number_after(o(), "Tip:"), t),
                  f"Expected a tip of about {tip}.")
    checker.check(f"Total is right when the user types {typed}",
                  lambda o=output, t=total: close_to(number_after(o(), "Total:"), t),
                  f"Expected a total of about {total}.")
    checker.check(f"Each person's share is right when the user types {typed}",
                  lambda o=output, e=each: close_to(number_after(o(), "Each person pays:"), e),
                  f"Expected each person to pay about {each}.")

sys.exit(checker.finish())
