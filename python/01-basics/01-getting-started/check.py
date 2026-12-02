"""Checks your work for Lesson 01.

Usage:
    python check.py               # check your work
    python check.py --solutions   # check the reference solutions
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, CheckError, number_after  # noqa: E402

checker = Checker(__file__)

checker.section("Mini practices")
ex = checker.load("exercises")
checker.check("Mini practice 1", lambda: checker.output_of(ex.exercise_1) == "Hello, world!",
              "Expected exactly: Hello, world!")
checker.check("Mini practice 2", lambda: checker.output_of(ex.exercise_2).strip() != "",
              "Nothing was printed.")
checker.check("Mini practice 3", lambda: checker.output_of(ex.exercise_3) == "42",
              "Expected: 42")
checker.check("Mini practice 4", lambda: checker.output_of(ex.exercise_4) == "Total: 10 apples",
              "Expected: Total: 10 apples")
checker.check("Mini practice 5", lambda: checker.output_of(ex.exercise_5) == "Python is fun",
              "Expected: Python is fun")

checker.section("Larger practice: Corner Shop receipt")


def lines():
    printed = [line for line in checker.run("practice").splitlines() if line.strip()]
    if not printed:
        raise CheckError("practice.py didn't print anything yet.")
    return printed


checker.check("First line is the shop name between === signs",
              lambda: lines()[0].startswith("===") and lines()[0].endswith("==="),
              "Your first line should look like: === CORNER SHOP ===")
checker.check("Apples line is correct", lambda: number_after(checker.run("practice"), "Apples:") == 6)
checker.check("Bread line is correct", lambda: number_after(checker.run("practice"), "Bread:") == 6)
checker.check("Milk line is correct", lambda: number_after(checker.run("practice"), "Milk:") == 4)
checker.check("Total line is correct", lambda: number_after(checker.run("practice"), "Total:") == 16)
checker.check("Last line is a thank-you message",
              lambda: "thank" in lines()[-1].lower(),
              "End with a thank-you line, like: Thank you for shopping!")

sys.exit(checker.finish())
