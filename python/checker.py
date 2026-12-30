"""Shared helper used by every lesson's and project's check.py.

Learners don't need to read or change this file.

A check.py uses it like this:

    checker = Checker(__file__)
    checker.section("Mini practices")
    exercises = checker.load("exercises")
    checker.check("Exercise 1", lambda: exercises.answer == 42, "Hint...")
    checker.section("Larger practice")
    output = lambda: checker.run("practice", inputs=["5", "10"])
    checker.check("Prints the total", lambda: "15" in output())
    sys.exit(checker.finish())

Run `python check.py --solutions` to check the reference solutions instead.
"""

import contextlib
import importlib.util
import io
import re
import subprocess
import sys
from pathlib import Path


class CheckError(Exception):
    """Raised inside a check to fail it with a helpful message."""


class _BrokenFile:
    """Stands in for a file that couldn't be loaded, so every check on it
    fails with the same clear message instead of a confusing crash."""

    def __init__(self, message):
        self._message = message

    def __getattr__(self, name):
        raise CheckError(self._message)


class Checker:
    def __init__(self, check_file):
        self.folder = Path(check_file).resolve().parent
        if "--solutions" in sys.argv[1:]:
            self.folder = self.folder / "solutions"
        self.passed = 0
        self.total = 0
        self._runs = {}

    def section(self, title):
        print(f"\n== {title} ==")

    def load(self, name):
        """Import name.py and return it as a module (its prints are hidden)."""
        path = self.folder / f"{name}.py"
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                spec.loader.exec_module(module)
        except SyntaxError as error:
            message = f"{name}.py has a syntax error on line {error.lineno}: {error.msg}"
            print(f"  !!    {message}")
            return _BrokenFile(f"Fix the syntax error in {name}.py first.")
        except Exception as error:
            message = f"{name}.py crashed: {type(error).__name__}: {error}"
            print(f"  !!    {message}")
            return _BrokenFile(f"Fix the crash in {name}.py first.")
        return module

    def output_of(self, func):
        """Call func and return what it printed, without the final newline."""
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            func()
        return buffer.getvalue().rstrip("\n")

    def run(self, name, inputs=()):
        """Run name.py as a program, typing each item of inputs as a line,
        and return everything it printed."""
        stdin = "".join(f"{line}\n" for line in inputs)
        key = (name, stdin)
        if key not in self._runs:
            try:
                self._runs[key] = subprocess.run(
                    [sys.executable, str(self.folder / f"{name}.py")],
                    input=stdin,
                    capture_output=True,
                    text=True,
                    timeout=10,
                )
            except subprocess.TimeoutExpired:
                self._runs[key] = None
        result = self._runs[key]
        if result is None:
            raise CheckError(f"{name}.py took too long to finish.")
        if result.returncode != 0:
            lines = result.stderr.strip().splitlines()
            last = lines[-1] if lines else "unknown error"
            if last.startswith("EOFError"):
                raise CheckError(f"{name}.py asked for more input() than the requirements list.")
            raise CheckError(f"{name}.py crashed: {last}")
        return result.stdout

    def check(self, label, test, hint=""):
        """Run one check. test is a function returning True (pass) or False."""
        self.total += 1
        try:
            ok, problem = bool(test()), hint
        except CheckError as error:
            ok, problem = False, str(error)
        except Exception as error:
            ok, problem = False, f"{type(error).__name__}: {error}"
        if ok:
            self.passed += 1
            print(f"  PASS  {label}")
        else:
            print(f"  ....  {label}")
            if problem:
                print(f"        → {problem}")

    def check_value(self, label, module, name, expected, hint=""):
        """Check that module.name equals expected and has the same type."""
        def test():
            actual = getattr(module, name, None)
            if actual is None:
                raise CheckError(f"`{name}` is still None.")
            # The type check stops "25" (a str) or 25.0 (a float) passing for 25.
            if type(actual) is not type(expected) or actual != expected:
                raise CheckError(f"`{name}` is {actual!r}. {hint}".strip())
            return True
        self.check(label, test)

    def finish(self):
        print(f"\n{self.passed}/{self.total} checks passed.")
        if self.passed == self.total:
            print("Great work! You're ready to move on.")
            return 0
        print("Keep going — fix the ones marked .... and run this again.")
        return 1


def number_after(text, label):
    """Find label in text and return the number printed right after it.

    number_after("Total: $16.50", "Total:") -> 16.5
    """
    match = re.search(re.escape(label) + r"\s*\$?\s*(-?[\d,]*\.?\d+)", text)
    if not match:
        raise CheckError(f'Couldn\'t find "{label}" followed by a number in the output.')
    return float(match.group(1).replace(",", ""))


def has_line(text, expected):
    """True if some line of text is exactly expected, ignoring spaces at the
    ends. The line may start with an input() prompt, because a prompt and the
    next thing printed share a line:

    has_line("Name: Total: 5\\nBye", "Total: 5") -> True
    has_line("Total: 50", "Total: 5")             -> False
    """
    for line in text.splitlines():
        line = line.strip()
        if line == expected or line.endswith(" " + expected):
            return True
    return False


def close_to(actual, expected, tolerance=0.01):
    return abs(actual - expected) <= tolerance
