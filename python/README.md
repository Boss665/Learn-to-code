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
2. Check it works by opening a terminal and running:
   ```bash
   python --version
   ```
   (On macOS/Linux you may need `python3` instead of `python`.)
3. Download or clone this repository, then `cd` into a lesson folder, e.g.
   `cd python/01-basics/01-getting-started`.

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
