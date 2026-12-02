"""Checks your work for Unit 2, Lesson 03.

Usage:
    python check.py               # check your work
    python check.py --solutions   # check the reference solutions
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, has_line  # noqa: E402

checker = Checker(__file__)

checker.section("Mini practices")
ex = checker.load("exercises")
checker.check_value("Mini practice 1", ex, "total", 5050,
                    "Start total at 0 and a counter at 1; add the counter while it is <= 100.")
checker.check_value("Mini practice 2", ex, "countdown", "5 4 3 2 1 Liftoff!",
                    "Add each number and a space, then add \"Liftoff!\" after the loop.")
checker.check_value("Mini practice 3 (power)", ex, "power", 1024,
                    "Keep doubling while power < 1000.")
checker.check_value("Mini practice 3 (doublings)", ex, "doublings", 10,
                    "Start doublings at 0 and add 1 each time round the loop.")
checker.check_value("Mini practice 4", ex, "weeks", 7, "Loop while savings < 100.")
checker.check_value("Mini practice 5", ex, "digit_count", 5,
                    "Keep doing number //= 10 and counting, until the number is 0.")
checker.check_value("Mini practice 6", ex, "first_multiple", 56,
                    "Start at 51 and break when the number % 7 == 0.")
checker.check_value("Mini practice 7", ex, "total_without_threes", 147,
                    "Add 1 to your counter BEFORE the continue, or the loop gets stuck.")

checker.section("Larger practice: Shopping total")

# (what the user types, items, total line, free delivery?, negative warnings)
CASES = [
    (["10", "2.5", "done"], 2, "Total: $12.50", False, 0),
    (["20", "-5", "30.25", "done"], 2, "Total: $50.25", True, 1),
    (["50", " DONE "], 1, "Total: $50.00", True, 0),
    (["-1", "-2", "4.99", "Done"], 1, "Total: $4.99", False, 2),
    (["done"], 0, "Total: $0.00", False, 0),
]

for inputs, items, total_line, free, negatives in CASES:
    typed = ", ".join(repr(text) for text in inputs)

    def output(inputs=inputs):
        return checker.run("practice", inputs)

    checker.check(f"Prints 'Items: {items}' when the user types {typed}",
                  lambda o=output, n=items: has_line(o(), f"Items: {n}"),
                  "Count only the prices you add, not negatives or 'done'.")
    checker.check(f"Prints '{total_line}' when the user types {typed}",
                  lambda o=output, t=total_line: has_line(o(), t),
                  "Use a format spec for 2 decimal places: {total:.2f}")
    if free:
        checker.check(f"Prints 'You get free delivery!' when the user types {typed}",
                      lambda o=output: "You get free delivery!" in o(),
                      "A total of 50 or more gets free delivery.")
    else:
        checker.check(f"No free delivery when the user types {typed}",
                      lambda o=output: "Total:" in o() and "free delivery" not in o(),
                      "Only a total of 50 or more gets free delivery.")
    if negatives:
        checker.check(f"Warns about {negatives} negative price(s) when the user types {typed}",
                      lambda o=output, n=negatives: o().count("Prices can't be negative.") == n,
                      "Print: Prices can't be negative.")

sys.exit(checker.finish())
