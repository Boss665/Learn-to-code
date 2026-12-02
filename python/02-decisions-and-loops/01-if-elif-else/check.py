"""Checks your work for Unit 2, Lesson 01.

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
checker.check_value("Mini practice 1", ex, "weather", "hot", "31 is above 25.")
checker.check_value("Mini practice 2", ex, "parity", "odd", "7 % 2 is 1, so 7 is odd.")
checker.check_value("Mini practice 3", ex, "grade", "C",
                    "Check from the top: >= 90, then >= 80, then >= 70.")
checker.check_value("Mini practice 4", ex, "message", "Welcome!", "Compare with ==.")
checker.check_value("Mini practice 5", ex, "said_yes", True,
                    "Try answer.strip().lower() == \"yes\" as your condition.")
checker.check_value("Mini practice 6", ex, "result", "Need $15 more.",
                    'Try f"Need ${price - balance} more."')
checker.check_value("Mini practice 7", ex, "size", "large",
                    "Python runs the FIRST true branch. Check height > 100 first.")
checker.check_value("Mini practice 8 (article)", ex, "article", "an", 'Try: if word[0] in "aeiou":')
checker.check_value("Mini practice 8 (phrase)", ex, "phrase", "an apple",
                    'Try f"{article} {word}"')

checker.section("Larger practice: Grade calculator")

# (score typed, expected grade, passed?, perfect?)
CASES = [
    ("85", "B", True, False),
    ("100", "A", True, True),
    ("90", "A", True, False),
    ("89", "B", True, False),
    ("72", "C", True, False),
    ("60", "D", True, False),
    ("59", "F", False, False),
    ("0", "F", False, False),
]

for typed, grade, passed, perfect in CASES:
    def output(typed=typed):
        return checker.run("practice", [typed])

    checker.check(f"Score {typed} prints 'Grade: {grade}'",
                  lambda o=output, g=grade: f"Grade: {g}" in o(),
                  "Check your elif chain, especially the boundaries (90, 80, 70, 60).")
    if passed:
        checker.check(f"Score {typed} prints 'You passed.'",
                      lambda o=output: "You passed." in o() and "did not pass" not in o(),
                      "60 or more is a pass.")
    else:
        checker.check(f"Score {typed} prints 'You did not pass.'",
                      lambda o=output: "You did not pass." in o() and "You passed." not in o(),
                      "Less than 60 is not a pass.")
    if perfect:
        checker.check(f"Score {typed} prints 'Perfect score!'",
                      lambda o=output: "Perfect score!" in o(),
                      "Use a separate if to check for exactly 100.")
    else:
        checker.check(f"Score {typed} does not print 'Perfect score!'",
                      lambda o=output: "Grade:" in o() and "Perfect score!" not in o(),
                      "Only a score of exactly 100 is perfect.")

sys.exit(checker.finish())
