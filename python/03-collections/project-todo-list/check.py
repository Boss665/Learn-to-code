"""Checks your Unit 3 project.

Usage:
    python check.py               # check your project
    python check.py --solutions   # check the sample solution

Each section below types a whole session of commands into your program and
checks what it prints.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from checker import Checker, has_line  # noqa: E402

checker = Checker(__file__)


def session(inputs):
    return checker.run("todo", inputs)


def prints(inputs, line, hint=""):
    checker.check(f"Prints '{line}'", lambda: has_line(session(inputs), line), hint)


def does_not_print(inputs, text, label, hint=""):
    checker.check(label,
                  lambda: "Goodbye!" in session(inputs) and text not in session(inputs),
                  hint)


# --- Session 1: the example from the README ---------------------------------
EXAMPLE = ["list", "add", "Buy milk", "add", "Walk the dog", "add", "buy MILK",
           "done", "2", "done", "7", "list", "dance", "quit"]

checker.section("Session 1: the example from README.md")
prints(EXAMPLE, "No tasks yet.", "With no tasks, list should print: No tasks yet.")
prints(EXAMPLE, "Added: Buy milk")
prints(EXAMPLE, "Added: Walk the dog")
prints(EXAMPLE, "That task is already on the list.",
       "Compare titles in lower case: 'buy MILK' matches 'Buy milk'.")
does_not_print(EXAMPLE, "Added: buy MILK", "Doesn't add the duplicate 'buy MILK'")
prints(EXAMPLE, "Completed: Walk the dog", "Task number 2 is tasks[1].")
prints(EXAMPLE, "No task with that number.", "There is no task 7.")
prints(EXAMPLE, "1. [ ] Buy milk", "Format: number, dot, space, [ ] or [x], space, title.")
prints(EXAMPLE, "2. [x] Walk the dog", "Done tasks show [x].")
prints(EXAMPLE, "Unknown command.")
prints(EXAMPLE, "You completed 1 of 2 tasks.")
prints(EXAMPLE, "Goodbye!")

# --- Session 2: messy commands, empty tasks, removing, bad numbers ----------
MESSY = ["  ADD ", "  Read a book ", "add", "   ", "add", "Cook dinner", "add", "Call Gran",
         "remove", "1", "list", "Done", "two", "done", "0", "done", "2",
         "REMOVE", "5", " LIST ", "quit"]

checker.section("Session 2: messy commands, removing and bad task numbers")
prints(MESSY, "Added: Read a book",
       "Clean the command with .strip().lower(), and the task with .strip().")
prints(MESSY, "Task can't be empty.", "A task of only spaces is empty once stripped.")
prints(MESSY, "Removed: Read a book", "remove 1 should remove the first task.")
does_not_print(MESSY, "[ ] Read a book", "The removed task isn't listed any more",
               "Remove the task from your list with .pop() or del.")
prints(MESSY, "1. [ ] Cook dinner", "After removing task 1, the others move up.")
prints(MESSY, "Completed: Call Gran")
prints(MESSY, "2. [x] Call Gran")
checker.check("Says 'No task with that number.' for 'two', '0' and '5'",
              lambda: session(MESSY).count("No task with that number.") == 3,
              "Check .isdigit() first, then that the number is from 1 to len(tasks).")
prints(MESSY, "You completed 1 of 2 tasks.")

# --- Session 3: quit straight away ------------------------------------------
QUIT = ["quit"]

checker.section("Session 3: quit straight away")
prints(QUIT, "You completed 0 of 0 tasks.")
prints(QUIT, "Goodbye!")

# --- Session 4: removing a done task, and stopping after quit ---------------
AFTER = ["add", "Shopping", "add", "Homework", "done", "1", "remove", "1", "list",
         "quit", "add", "Too late"]

checker.section("Session 4: removing a done task, then quitting")
prints(AFTER, "Removed: Shopping")
prints(AFTER, "1. [ ] Homework", "After removing task 1, Homework is task 1.")
prints(AFTER, "You completed 0 of 1 tasks.",
       "Count the done tasks that are still on the list when the user quits.")
does_not_print(AFTER, "Too late", "Stops asking for commands after quit",
               "Use break to leave the loop when the user types quit.")

sys.exit(checker.finish())
