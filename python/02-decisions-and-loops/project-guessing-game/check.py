"""Checks your Unit 2 project.

Usage:
    python check.py               # check your project
    python check.py --solutions   # check the sample solution

The secret number is random, so this checker plays your game in a way that
works for ANY secret number: it guesses 1, 2, 3, ... in order. Every guess
before the right one must then be "Too low!", and the number of guesses tells
it what the secret was. It also plays 100, 99, 98, ... to test "Too high!".
"""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, CheckError  # noqa: E402

checker = Checker(__file__)

UP = [str(n) for n in range(1, 101)]
DOWN = [str(n) for n in range(100, 0, -1)]
OUT_OF_RANGE = ["0", "101", "-5"]


def play(inputs):
    return checker.run("guessing_game", inputs)


def guess_count(output):
    """Find N in 'You got it in N guesses!'."""
    match = re.search(r"You got it in (\d+) guess", output)
    if not match:
        raise CheckError("Couldn't find 'You got it in N guesses!' in the output.")
    return int(match.group(1))


def rating_for(guesses):
    if guesses <= 5:
        return "Amazing!"
    if guesses <= 10:
        return "Nice work!"
    return "Keep practising!"


def ends_with_rating(output):
    guesses = guess_count(output)
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    expected = rating_for(guesses)
    if not lines or not lines[-1].endswith(expected):
        raise CheckError(f"After {guesses} guesses, the last line should be '{expected}'.")
    return True


checker.section("Player guesses 1, 2, 3, ... in order")
checker.check("Says 'You got it in N guesses!'",
              lambda: guess_count(play(UP)) >= 1,
              "Print: You got it in N guesses!")
checker.check("Says 'Too low!' for every wrong guess",
              lambda: play(UP).count("Too low!") == guess_count(play(UP)) - 1,
              "Every guess smaller than the secret should print: Too low!")
checker.check("Never says 'Too high!' (every guess was too low)",
              lambda: "You got it in" in play(UP) and "Too high!" not in play(UP),
              "Only print Too high! when the guess is bigger than the secret.")
checker.check("Prints the right rating at the end",
              lambda: ends_with_rating(play(UP)))

checker.section("Player guesses 100, 99, 98, ... in order")
checker.check("Says 'You got it in N guesses!'",
              lambda: guess_count(play(DOWN)) >= 1,
              "Print: You got it in N guesses!")
checker.check("Says 'Too high!' for every wrong guess",
              lambda: play(DOWN).count("Too high!") == guess_count(play(DOWN)) - 1,
              "Every guess bigger than the secret should print: Too high!")
checker.check("Never says 'Too low!' (every guess was too high)",
              lambda: "You got it in" in play(DOWN) and "Too low!" not in play(DOWN),
              "Only print Too low! when the guess is smaller than the secret.")
checker.check("Prints the right rating at the end",
              lambda: ends_with_rating(play(DOWN)))

checker.section("Player guesses 0, 101 and -5 first, then 1, 2, 3, ...")
checker.check("Says 'Out of range!' three times",
              lambda: play(OUT_OF_RANGE + UP).count("Out of range!") == 3,
              "If the guess is less than 1 or more than 100, print: "
              "Out of range! Pick a number from 1 to 100.")
checker.check("Doesn't count out-of-range guesses",
              lambda: guess_count(play(OUT_OF_RANGE + UP))
              == play(OUT_OF_RANGE + UP).count("Too low!") + 1,
              "Only add 1 to your guess count for guesses from 1 to 100.")
checker.check("Out-of-range guesses don't also say 'Too low!' or 'Too high!'",
              lambda: "Too high!" not in play(OUT_OF_RANGE + UP)
              and play(OUT_OF_RANGE + UP).count("Too low!") == guess_count(play(OUT_OF_RANGE + UP)) - 1,
              "Use if/elif so each guess prints exactly one message.")

sys.exit(checker.finish())
