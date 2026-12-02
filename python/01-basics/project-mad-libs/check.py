"""Checks your Unit 1 project.

Usage:
    python check.py               # check your project
    python check.py --solutions   # check the sample solution
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker  # noqa: E402

checker = Checker(__file__)


def play(inputs):
    return checker.run("mad_libs", inputs)


CASES = [
    # (what the player types, expected name in the story, expected lower-case words, doubled)
    (["  alex ", "SPARKLY", "Teapot", "dancing  ", "the moon", " 7 "],
     "Alex", ["sparkly", "teapot", "dancing", "the moon"], 14),
    (["sam lee", "Grumpy", "  BANANA", "Juggling", "Paris", "21"],
     "Sam Lee", ["grumpy", "banana", "juggling", "paris"], 42),
]

for inputs, name, words, doubled in CASES:
    typed = ", ".join(repr(text) for text in inputs)
    checker.section(f"Player types {typed}")

    checker.check("Title includes the name in UPPER CASE",
                  lambda i=inputs, n=name: n.upper() in play(i))
    checker.check("Title has a border of = signs",
                  lambda i=inputs: "===" in play(i),
                  "Print a line of = signs above and below the title.")
    checker.check(f"Story uses the name in Title Case ({name})",
                  lambda i=inputs, n=name: n in play(i),
                  "Clean the name with .strip() and .title().")
    for word in words:
        checker.check(f"Story uses '{word}' in lower case",
                      lambda i=inputs, w=word: w in play(i),
                      "Clean each word with .strip() and .lower().")
    checker.check(f"Story includes the number doubled ({doubled})",
                  lambda i=inputs, d=doubled: str(d) in play(i),
                  "Convert the number with int(), then multiply by 2.")
    checker.check("Story has at least three sentences",
                  lambda i=inputs: play(i).count(".") >= 3,
                  "Write at least three sentences, each ending with a full stop.")
    checker.check("Ends with 'Story length: N characters'",
                  lambda i=inputs: re.search(r"Story length: \d+ characters", play(i)),
                  "Build the story in a variable and print len(story).")

sys.exit(checker.finish())
