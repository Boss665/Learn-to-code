# Python Course

A free, beginner-friendly Python course. No prior programming experience needed.

## How this course works

The course is split into **units**. Each unit covers one big topic, contains a
few short **lessons**, and ends with a **project** that uses everything from
that unit.

```
python/
├── 01-basics/                      ← a unit
│   ├── README.md                   ← unit overview and lesson list
│   ├── 01-getting-started/         ← a lesson
│   ├── 02-variables-and-types/
│   ├── 03-working-with-strings/
│   └── project-mad-libs/           ← the unit project
└── ...
```

Every lesson ends the same way:

1. **✏️ Mini practices:** quick drills on each new idea.
2. **🏋️ Larger practice:** a small program built from a list of **requirements**.
3. **✅ Check your work:** run `python check.py` to test both.

Each lesson folder contains:

| File | What it's for |
|------|---------------|
| `lesson.md` | Read this first. Explains the concepts with examples. |
| `exercises.py` | Mini practices. Fill in the blanks. |
| `practice.py` | Larger practice. Write your program here. |
| `check.py` | Run `python check.py` to test your work. |
| `solutions/` | Stuck? Peek here — but try first! |

## Setup

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/).
   On Windows, tick **"Add python.exe to PATH"** in the installer.
2. Download or clone this repository.
3. Pick where you'll write and run your code: **VS Code** (recommended) or a
   plain terminal.

### Option A: VS Code (recommended)

[Visual Studio Code](https://code.visualstudio.com/) is a free code editor that
works on Windows, macOS and Linux.

1. Install VS Code, open it, go to the **Extensions** view (the four-squares
   icon on the left), search for **Python** and install the one by
   **Microsoft**.
2. Choose **File → Open Folder…** and open the lesson folder you're working on,
   e.g. `python/01-basics/01-getting-started`.
3. Open a file and click **▶ Run Python File** in the top-right corner.
   The output appears in the **Terminal** panel at the bottom. If the program
   asks a question with `input()`, click in that panel and type your answer.
4. To check your work, open `check.py` and click **▶** in the same way.

> **Tip:** if VS Code asks you to *select a Python interpreter*, pick the
> version you installed in step 1.

You can also use VS Code's built-in terminal (**Terminal → New Terminal**)
and type commands like `python check.py` yourself.

### Option B: A terminal

1. Check Python works by opening a terminal and running:
   ```bash
   python --version
   ```
   (On macOS/Linux you may need `python3` instead of `python`.)
2. `cd` into a lesson folder, e.g. `cd python/01-basics/01-getting-started`.
3. Run a file with `python practice.py`, and check your work with `python check.py`.

## Syllabus

### [Unit 1: Python Basics](01-basics/README.md) — ✅ Ready
1. ✅ [Getting started: running code, `print`, comments](01-basics/01-getting-started/lesson.md)
2. ✅ [Variables and types: numbers, strings, booleans](01-basics/02-variables-and-types/lesson.md)
3. ✅ [Working with strings: indexing, slicing, methods, formatting](01-basics/03-working-with-strings/lesson.md)
- 🛠 [Project: Mad Libs story generator](01-basics/project-mad-libs/README.md)

### Unit 2: Making Decisions and Loops — Planned
1. `if`, `elif`, `else`
2. Combining conditions: `and`, `or`, `not`
3. `while` loops
4. `for` loops and `range`
- 🛠 Project: number guessing game

### Unit 3: Collections — Planned
1. Lists
2. Tuples
3. Dictionaries
4. Sets
- 🛠 Project: to-do list manager

### Unit 4: Functions — Planned
1. Defining and calling functions
2. Parameters and return values
3. Default and keyword arguments
4. Scope: where variables live
- 🛠 Project: unit converter

### Unit 5: Files and Errors — Planned
1. Reading and writing files
2. Exceptions and `try` / `except`
3. Raising your own errors
- 🛠 Project: journal app that saves to a file

### Unit 6: Organizing Code — Planned
1. Importing and using Python modules
2. A tour of the standard library
3. Writing your own modules and packages
- 🛠 Project: multi-file quiz program

### Unit 7: Classes and Objects — Planned
1. Classes, objects and attributes
2. Methods
3. Inheritance
- 🛠 Project: text adventure game

### Unit 8: Final Project — Planned
Plan and build a complete program of your own, using everything from the course.
