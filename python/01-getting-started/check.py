"""Checks your answers in exercises.py.

Usage:
    python check.py              # check your exercises
    python check.py solutions    # check the reference solutions
"""

import contextlib
import importlib
import io
import sys


def output_of(func):
    """Run func and return everything it printed, without trailing newline."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        func()
    return buffer.getvalue().rstrip("\n")


def check_1(m):
    return output_of(m.exercise_1) == "Hello, world!", 'Expected: Hello, world!'


def check_2(m):
    return output_of(m.exercise_2).strip() != "", "Nothing was printed."


def check_3(m):
    return output_of(m.exercise_3) == "42", "Expected: 42"


def check_4(m):
    return output_of(m.exercise_4) == "Total: 10 apples", "Expected: Total: 10 apples"


def check_5(m):
    return output_of(m.exercise_5) == "Python is fun", "Expected: Python is fun"


CHECKS = [check_1, check_2, check_3, check_4, check_5]


def main():
    module_name = sys.argv[1] if len(sys.argv) > 1 else "exercises"
    try:
        module = importlib.import_module(module_name)
    except SyntaxError as error:
        print(f"Your file has a syntax error on line {error.lineno}: {error.msg}")
        return 1

    passed = 0
    for number, check in enumerate(CHECKS, start=1):
        try:
            ok, hint = check(module)
        except Exception as error:  # show beginners the error instead of a crash
            ok, hint = False, f"Your code raised {type(error).__name__}: {error}"
        if ok:
            passed += 1
            print(f"Exercise {number}: PASS")
        else:
            print(f"Exercise {number}: not yet — {hint}")

    print(f"\n{passed}/{len(CHECKS)} passed.")
    if passed == len(CHECKS):
        print("Great work! On to the next lesson.")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
