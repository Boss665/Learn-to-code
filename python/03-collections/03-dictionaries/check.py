"""Checks your work for Unit 3, Lesson 03.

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
checker.check_value("Mini practice 1", ex, "ben_age", 14, 'Try ages["Ben"].')
checker.check_value("Mini practice 2", ex, "dee_age", 0, 'Try ages.get("Dee", 0).')
checker.check_value("Mini practice 3", ex, "people_count", 3, "Try len(ages).")
checker.check_value("Mini practice 4", ex, "has_cy", True, 'Try "Cy" in ages.')
checker.check_value("Mini practice 5", ex, "total_age", 37, "Try sum(ages.values()).")
checker.check_value("Mini practice 6", ex, "oldest", "Ben",
                    "Loop with: for name, age in ages.items(): and remember the oldest so far.")
checker.check_value("Mini practice 7", ex, "capitals", {"Japan": "Tokyo", "Kenya": "Nairobi"},
                    'Use capitals["Kenya"] = ..., capitals["Japan"] = ... and del capitals["France"].')
checker.check_value("Mini practice 8", ex, "letter_counts", {"b": 1, "a": 3, "n": 2},
                    "Start with {} and use: counts[letter] = counts.get(letter, 0) + 1")
checker.check_value("Mini practice 9", ex, "sold_out", ["apples", "plums"],
                    "Start with [] and append each item whose amount is 0.")

checker.section("Larger practice: Word counter")

# (text typed, total, unique, word lines in order, most common line)
CASES = [
    ("The cat saw the dog. The dog ran!", 8, 5,
     ["the: 3", "cat: 1", "saw: 1", "dog: 2", "ran: 1"], "Most common: the (3 times)"),
    ("Hello, hello? HELLO! goodbye .", 4, 2,
     ["hello: 3", "goodbye: 1"], "Most common: hello (3 times)"),
    ("red blue blue red green", 5, 3,
     ["red: 2", "blue: 2", "green: 1"], "Most common: red (2 times)"),
    ("he said the end", 4, 4,
     ["he: 1", "said: 1", "the: 1", "end: 1"], "Most common: he (1 times)"),
]


def in_order(output, lines):
    """True if the lines appear in this order (each on a line of its own)."""
    printed = [line.strip() for line in output.splitlines()]
    position = -1
    for expected in lines:
        for index in range(position + 1, len(printed)):
            if printed[index] == expected or printed[index].endswith(" " + expected):
                position = index
                break
        else:
            raise CheckError(f"Couldn't find '{expected}' after the line before it.")
    return True


for text, total, unique, word_lines, most_common in CASES:
    def output(text=text):
        return checker.run("practice", [text])

    checker.section(f"User types {text!r}")
    checker.check(f"Prints 'Total words: {total}'",
                  lambda o=output, t=total: has_line(o(), f"Total words: {t}"),
                  "Strip .,!? from each word and skip any word that ends up empty.")
    checker.check(f"Prints 'Unique words: {unique}'",
                  lambda o=output, u=unique: has_line(o(), f"Unique words: {u}"),
                  "The number of different words is len(your_dictionary).")
    for line in word_lines:
        checker.check(f"Prints '{line}'",
                      lambda o=output, e=line: has_line(o(), e),
                      "Make the text lower case, and strip .,!? from each word.")
    checker.check("Words are listed in the order they first appear",
                  lambda o=output, e=word_lines: in_order(o(), e),
                  "Loop over your dictionary's .items(): it keeps the order you added things.")
    checker.check(f"Prints '{most_common}'",
                  lambda o=output, e=most_common: has_line(o(), e),
                  "Use > (not >=) when looking for the biggest count, so ties go to the first word.")

sys.exit(checker.finish())
