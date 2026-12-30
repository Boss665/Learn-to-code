"""Checks your work for Unit 3, Lesson 04.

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
checker.check_value("Mini practice 1", ex, "unique_numbers", {1, 2, 3}, "Try set(numbers).")
checker.check_value("Mini practice 2", ex, "different_count", 3, "Try len(set(numbers)).")
checker.check_value("Mini practice 3", ex, "letters", {"m", "i", "s", "p"}, "Try set(word).")
checker.check_value("Mini practice 4", ex, "in_both", {"Ana", "Cy"}, "Try team_a & team_b.")
checker.check_value("Mini practice 5", ex, "everyone", {"Ana", "Ben", "Cy", "Dee"},
                    "Try team_a | team_b.")
checker.check_value("Mini practice 6", ex, "only_a", {"Ben"}, "Try team_a - team_b.")
checker.check_value("Mini practice 7", ex, "just_one", {"Ben", "Dee"}, "Try team_a ^ team_b.")
checker.check_value("Mini practice 8", ex, "empty", set(),
                    "{} makes an empty dictionary. Use set() for an empty set.")
checker.check_value("Mini practice 9", ex, "tags", {"python", "fun"},
                    'Use tags.add("fun") and tags.discard("code").')
checker.check_value("Mini practice 10", ex, "team_a_text", "Ana, Ben, Cy",
                    'Try ", ".join(sorted(team_a)).')

checker.section("Larger practice: Shared hobbies")

# (your hobbies, friend's hobbies) -> expected lines
CASES = [
    (("chess, Hiking, reading", "swimming,hiking,  CHESS,"),
     ["In common: chess, hiking", "Only you: reading", "Only your friend: swimming",
      "All hobbies: chess, hiking, reading, swimming"]),
    (("Football, football ,art", "music"),
     ["In common: none", "Only you: art, football", "Only your friend: music",
      "All hobbies: art, football, music"]),
    (("Coding, gaming", "gaming, coding"),
     ["In common: coding, gaming", "Only you: none", "Only your friend: none",
      "All hobbies: coding, gaming"]),
    (("", " , "),
     ["In common: none", "Only you: none", "Only your friend: none", "All hobbies: none"]),
]

for inputs, lines in CASES:
    def output(inputs=inputs):
        return checker.run("practice", inputs)

    checker.section(f"User types {inputs[0]!r} and {inputs[1]!r}")
    for line in lines:
        checker.check(f"Prints '{line}'",
                      lambda o=output, e=line: has_line(o(), e),
                      "Clean each hobby with .strip().lower(), skip empty ones, and "
                      "print ', '.join(sorted(...)) or 'none'.")

sys.exit(checker.finish())
