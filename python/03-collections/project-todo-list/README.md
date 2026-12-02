# Unit 3 Project: To-Do List Manager

Time to put the whole unit together! You'll build a to-do list program that
the user controls by typing commands. It keeps going until they type `quit`.

**You'll use:** lists, dictionaries, `while` loops, `if` / `elif` / `else`,
`enumerate`, `.isdigit()`, `input()` and f-strings.

## How it works

The program keeps asking for a command. Each command does one job:

| Command | What it does |
|---------|--------------|
| `add` | asks for a task and adds it to the list |
| `list` | shows every task, numbered, with a tick box |
| `done` | asks for a task number and marks that task as done |
| `remove` | asks for a task number and removes that task |
| `quit` | prints a summary and ends the program |

> **Tip:** store your tasks as a **list of dictionaries**, one dictionary per
> task, like `{"title": "Buy milk", "done": False}`. Then `tasks[0]["done"]`
> tells you whether the first task is done.

## Requirements

Write your program in `todo.py`.

- [ ] Start with an empty list of tasks.
- [ ] Keep asking for a command with `input()` until the user types `quit`.
  Commands should work whatever capitals or spaces the user types
  (`ADD`, ` List `...).
- [ ] **`add`**: ask for the task with `input()` and remove spaces from both
  ends. Then:
  - if it's empty, print `Task can't be empty.`
  - if a task with the same title is already on the list (ignoring capitals),
    print `That task is already on the list.`
  - otherwise, add it as not done and print `Added:` and the task, like
    `Added: Buy milk`
- [ ] **`list`**: if there are no tasks, print `No tasks yet.` Otherwise print
  each task on its own line, numbered from 1, with `[ ]` if it isn't done or
  `[x]` if it is, like `1. [ ] Buy milk` or `2. [x] Walk the dog`.
- [ ] **`done`**: ask for the task number with `input()`.
  - If it isn't the number of a task on the list, print
    `No task with that number.` (This includes anything that isn't a whole
    number: use `.isdigit()` to check before you call `int()`!)
  - Otherwise, mark that task as done and print `Completed:` and the task, like
    `Completed: Buy milk`
- [ ] **`remove`**: ask for the task number, with the same check as `done`.
  If it's valid, remove that task from the list and print `Removed:` and the
  task, like `Removed: Buy milk`
- [ ] **`quit`**: print `You completed N of M tasks.`, where `M` is how many
  tasks are on the list and `N` is how many of them are done. Then print
  `Goodbye!` and end the program.
- [ ] Anything else: print `Unknown command.`

> **Remember:** the user counts from 1, but Python counts from 0. Task number
> `1` is `tasks[0]`.

## Example run

```
Commands: add, list, done, remove, quit
Command: list
No tasks yet.
Command: add
Task: Buy milk
Added: Buy milk
Command: add
Task: Walk the dog
Added: Walk the dog
Command: add
Task: buy MILK
That task is already on the list.
Command: done
Task number: 2
Completed: Walk the dog
Command: done
Task number: 7
No task with that number.
Command: list
1. [ ] Buy milk
2. [x] Walk the dog
Command: dance
Unknown command.
Command: quit
You completed 1 of 2 tasks.
Goodbye!
```

## Check your work

```bash
python check.py
```

The checker types whole sessions of commands into your program and checks
what it prints.

When everything says `PASS`, you've finished Unit 3. 🎉

## Stretch goals (optional)

These aren't checked. Try them if you want an extra challenge:

- Add an `undo` command that marks a done task as not done again.
- Add a `clear` command that removes every task that's done.
- Let each task have a priority (`high`, `medium` or `low`), and show high
  priority tasks first in `list`.
- Add a `stats` command that shows how many tasks are done and not done.

Stuck? A sample answer is in `solutions/todo.py` — but try first!
