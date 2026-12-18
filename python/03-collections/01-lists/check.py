"""Checks your work for Unit 3, Lesson 01.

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
checker.check_value("Mini practice 1", ex, "first_fruit", "apple", "Index 0 is the first item.")
checker.check_value("Mini practice 2", ex, "last_fruit", "elderberry", "Index -1 is the last item.")
checker.check_value("Mini practice 3", ex, "fruit_count", 5, "Try len(fruits).")
checker.check_value("Mini practice 4", ex, "middle", ["banana", "cherry", "date"],
                    "Try fruits[1:4]: it stops BEFORE index 4.")
checker.check_value("Mini practice 5", ex, "has_cherry", True, 'Try "cherry" in fruits.')
checker.check_value("Mini practice 6", ex, "biggest", 12, "Try max(numbers).")
checker.check_value("Mini practice 7", ex, "numbers_total", 29, "Try sum(numbers).")
checker.check_value("Mini practice 8 (sorted copy)", ex, "numbers_sorted", [1, 3, 5, 8, 12],
                    "Try sorted(numbers). (numbers.sort() gives back None!)")
checker.check("Mini practice 8 (numbers unchanged)",
              lambda: ex.numbers_sorted is not None and ex.numbers == [8, 3, 12, 5, 1],
              "Use sorted(numbers), which makes a new list, not numbers.sort().")
checker.check_value("Mini practice 9", ex, "shopping", ["free-range eggs", "bread"],
                    "Use .append(), .remove(), then shopping[0] = ...")
checker.check_value("Mini practice 10", ex, "squares", [1, 4, 9, 16, 25],
                    "Start with squares = [], then append number * number inside the loop.")
checker.check_value("Mini practice 11", ex, "words", ["the", "quick", "brown", "fox"],
                    "Try sentence.split().")
checker.check_value("Mini practice 12", ex, "joined", "the-quick-brown-fox",
                    'Try "-".join(words).')

checker.section("Larger practice: Class scores")

# (scores typed) -> (highest, lowest, average text, above average)
CASES = [
    ([72, 90, 55], (90, 55, "72.33", 1)),
    ([80, 80, 80, 80], (80, 80, "80.00", 0)),
    ([100], (100, 100, "100.00", 0)),
    ([50, 60, 70, 80, 95], (95, 50, "71.00", 2)),
    ([10, 100, 45, 0, 67, 89], (100, 0, "51.83", 3)),
]

for scores, (highest, lowest, average, above) in CASES:
    inputs = [str(len(scores))] + [str(score) for score in scores]

    def output(inputs=inputs):
        return checker.run("practice", inputs)

    checker.section(f"User types {', '.join(inputs)}")
    for expected in [f"Highest: {highest}", f"Lowest: {lowest}", f"Average: {average}",
                     f"Above average: {above}", f"Sorted: {sorted(scores)}"]:
        checker.check(f"Prints '{expected}'",
                      lambda o=output, e=expected: has_line(o(), e),
                      "Check the requirements. Ask for exactly as many scores as the "
                      "user said, and print the average with {average:.2f}.")

sys.exit(checker.finish())
