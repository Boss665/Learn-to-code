"""Checks your answers in exercises.py.

Usage:
    python check.py              # check your exercises
    python check.py solutions    # check the reference solutions
"""

import importlib
import sys

# (variable name, expected value, hint)
CHECKS = [
    ("my_number", 25, "Should be the int 25."),
    ("my_height", 1.75, "Should be the float 1.75."),
    ("my_text", "Learning Python", 'Should be the string "Learning Python".'),
    ("is_learning", True, "Should be the boolean True (no quotes)."),
    ("slices_each", 2, "Try whole-number division: //"),
    ("slices_left", 2, "Try the remainder operator: %"),
    ("full_name", "Grace Hopper", "Join with +, and don't forget the space."),
    ("sentence", "Grace Hopper was born in 1906", 'Try f"{full_name} was born in ..."'),
    ("total", 52, "Convert with int() before adding."),
    ("is_bigger", True, "Use the > operator."),
]


def main():
    module_name = sys.argv[1] if len(sys.argv) > 1 else "exercises"
    try:
        module = importlib.import_module(module_name)
    except SyntaxError as error:
        print(f"Your file has a syntax error on line {error.lineno}: {error.msg}")
        return 1
    except Exception as error:
        print(f"Your file raised {type(error).__name__}: {error}")
        return 1

    passed = 0
    for number, (name, expected, hint) in enumerate(CHECKS, start=1):
        actual = getattr(module, name, None)
        # type() check stops e.g. "25" (a str) or 25.0 (a float) passing for 25.
        if type(actual) is type(expected) and actual == expected:
            passed += 1
            print(f"Exercise {number}: PASS")
        elif actual is None:
            print(f"Exercise {number}: not yet — `{name}` is still None.")
        else:
            print(f"Exercise {number}: not yet — `{name}` is {actual!r}. {hint}")

    print(f"\n{passed}/{len(CHECKS)} passed.")
    if passed == len(CHECKS):
        print("Great work! On to the next lesson.")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
