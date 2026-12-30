"""Checks your work for Unit 3, Lesson 02.

Usage:
    python check.py               # check your work
    python check.py --solutions   # check the reference solutions
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, CheckError, has_line  # noqa: E402

checker = Checker(__file__)

checker.section("Mini practices")
ex = checker.load("exercises")
checker.check_value("Mini practice 1", ex, "y", 7, "Index 1 is the second item.")
checker.check_value("Mini practice 2", ex, "colour_count", 4, "Try len(colours).")
checker.check_value("Mini practice 3", ex, "green_count", 2, 'Try colours.count("green").')
checker.check_value("Mini practice 4 (name)", ex, "name", "Ada", "Try: name, age, city = person")
checker.check_value("Mini practice 4 (age)", ex, "age", 36, "Try: name, age, city = person")
checker.check_value("Mini practice 4 (city)", ex, "city", "London", "Try: name, age, city = person")
checker.check_value("Mini practice 5 (a)", ex, "a", 2, "Try: a, b = b, a")
checker.check_value("Mini practice 5 (b)", ex, "b", 1, "Try: a, b = b, a")
checker.check_value("Mini practice 6", ex, "one_item", (5,),
                    "(5) is just the number 5. Add a comma: (5,)")
checker.check_value("Mini practice 7", ex, "numbers_tuple", (1, 2, 3), "Try tuple(numbers_list).")
checker.check_value("Mini practice 8", ex, "total_price", 9,
                    "Start at 0, then: for item, price in prices: ...")
checker.check_value("Mini practice 9", ex, "top_name", "Ben",
                    "Keep track of the best score so far, and the name that goes with it.")

checker.section("Larger practice: Race results")

# runners as (name typed, time) in the order they are typed
CASES = [
    [("Ben", 58), ("Ana", 52), ("Cy", 61)],
    [("  Zoe ", 75), ("Max", 60), ("Lee", 60), ("Ivy", 90)],
    [("Solo", 42)],
]


def expected_lines(runners):
    """Work out what the results should look like."""
    ordered = sorted((time, name.strip()) for name, time in runners)
    lines = [f"{place}. {name} ({time}s)" for place, (time, name) in enumerate(ordered, start=1)]
    return lines, ordered[0][1], ordered[-1][0] - ordered[0][0]


def in_order(output, lines):
    """True if every line appears, in this order."""
    position = -1
    for line in lines:
        found = output.find(line, position + 1)
        if found == -1:
            raise CheckError(f"Couldn't find '{line}' after the line before it.")
        position = found
    return True


for runners in CASES:
    inputs = [str(len(runners))]
    for name, time in runners:
        inputs += [name, str(time)]
    lines, winner, gap = expected_lines(runners)

    def output(inputs=inputs):
        return checker.run("practice", inputs)

    checker.section(f"User types {', '.join(repr(text) for text in inputs)}")
    checker.check("Prints 'Results:'", lambda o=output: "Results:" in o())
    for line in lines:
        checker.check(f"Prints '{line}'",
                      lambda o=output, e=line: has_line(o(), e),
                      "Format each line like: 1. Ana (52s). Remember to .strip() the names.")
    checker.check("Results are fastest first",
                  lambda o=output, e=lines: in_order(o(), e),
                  "Sort the list of (time, name) tuples.")
    checker.check(f"Prints 'Winner: {winner}'",
                  lambda o=output, w=winner: has_line(o(), f"Winner: {w}"))
    checker.check(f"Prints 'Gap: {gap}s'",
                  lambda o=output, g=gap: has_line(o(), f"Gap: {g}s"),
                  "Subtract the fastest time from the slowest.")

sys.exit(checker.finish())
