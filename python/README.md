# Python Course

A free, beginner-friendly Python course. No prior programming experience needed.

## How this course works

The course is split into **modules**. Each module covers one big topic,
contains a few short **lessons**, and ends with a small **project** that uses
everything from that module.

```
python/
├── 01-basics/                  ← a module
│   ├── README.md               ← module overview and lesson list
│   ├── 01-getting-started/     ← a lesson
│   └── 02-variables-and-types/
└── ...
```

Each lesson is a folder containing:

| File | What it's for |
|------|---------------|
| `lesson.md` | Read this first. Explains the concepts with examples. |
| `exercises.py` | Your turn. Fill in the functions marked `TODO`. |
| `check.py` | Run this to test your answers: `python check.py` |
| `solutions.py` | Stuck? Peek here — but try first! |

## Setup

1. Install Python 3.10 or newer from [python.org](https://www.python.org/downloads/).
2. Check it works by opening a terminal and running:
   ```bash
   python --version
   ```
   (On macOS/Linux you may need `python3` instead of `python`.)
3. Download or clone this repository, then `cd` into a lesson folder, e.g.
   `cd python/01-basics/01-getting-started`.

## Syllabus

### [Module 1: Python Basics](01-basics/README.md) — 🚧 In progress
1. ✅ [Getting started: running code, `print`, comments](01-basics/01-getting-started/lesson.md)
2. ✅ [Variables and types: numbers, strings, booleans](01-basics/02-variables-and-types/lesson.md)
3. Working with strings: methods, slicing, formatting
- 🛠 Project: Mad Libs story generator

### Module 2: Making Decisions and Loops — Planned
1. `if`, `elif`, `else`
2. Combining conditions: `and`, `or`, `not`
3. `while` loops
4. `for` loops and `range`
- 🛠 Project: number guessing game

### Module 3: Collections — Planned
1. Lists
2. Tuples
3. Dictionaries
4. Sets
- 🛠 Project: to-do list manager

### Module 4: Functions — Planned
1. Defining and calling functions
2. Parameters and return values
3. Default and keyword arguments
4. Scope: where variables live
- 🛠 Project: unit converter

### Module 5: Files and Errors — Planned
1. Reading and writing files
2. Exceptions and `try` / `except`
3. Raising your own errors
- 🛠 Project: journal app that saves to a file

### Module 6: Organizing Code — Planned
1. Importing and using Python modules
2. A tour of the standard library
3. Writing your own modules and packages
- 🛠 Project: multi-file quiz program

### Module 7: Classes and Objects — Planned
1. Classes, objects and attributes
2. Methods
3. Inheritance
- 🛠 Project: text adventure game

### Module 8: Final Project — Planned
Plan and build a complete program of your own, using everything from the course.
