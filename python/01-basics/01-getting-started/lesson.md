# Lesson 01: Getting Started

## What is a program?

A program is a list of instructions for the computer. Python reads your
instructions **from top to bottom**, one line at a time, and does what each
line says.

## Your first program

Create a file called `hello.py` containing:

```python
print("Hello, world!")
```

In VS Code, click **▶ Run Python File** in the top-right corner. Or run it
from a terminal in the same folder:

```bash
python hello.py
```

You should see:

```
Hello, world!
```

`print` is a **function**: a named action Python already knows how to do.
The thing inside the parentheses is what you give it — here, a piece of text.

## Text in quotes is a *string*

Text wrapped in quotes is called a **string**. Single or double quotes both work:

```python
print("I like Python")
print('Me too')
```

Without quotes, Python thinks you mean a name it should look up, and you get an error:

```python
print(Hello)   # NameError: name 'Hello' is not defined
```

## Printing several things

Give `print` several things separated by commas; it puts a space between them:

```python
print("I am", 12, "years old")   # I am 12 years old
```

## Comments

Anything after a `#` is a **comment**. Python ignores it — it's a note for humans.

```python
# This line does nothing
print("This runs")  # a comment can go at the end of a line, too
```

## Python as a calculator

```python
print(2 + 3)    # 5
print(10 - 4)   # 6
print(3 * 4)    # 12
print(10 / 4)   # 2.5
```

Notice `print(2 + 3)` shows `5`, but `print("2 + 3")` shows `2 + 3`.
Quotes mean "this exact text"; no quotes means "work this out".

## Reading errors

Errors are normal — every programmer sees them all day. Python tells you the
**line number** and the **kind of error**. Read the last line first:

```
  File "hello.py", line 1
    print("Hello)
          ^
SyntaxError: unterminated string literal
```

This says: on line 1, a string was started but never closed (missing `"`).

## Practice

### ✏️ Mini practices

Open `exercises.py`. Each mini practice is a small function with a `TODO`.
Replace the `TODO` line with your code.

> **Why functions?** Your mini practices are wrapped in `def ...:` so the
> checker can test them. You'll learn how functions work in Unit 4 — for now,
> just write your code where it says `TODO`, indented the same way.

### 🏋️ Larger practice: Corner Shop receipt

Open `practice.py` and write a program that prints a receipt for this shopping trip:

- 3 apples at 2 each
- 2 loaves of bread at 3 each
- 1 milk at 4

**Requirements**

- [ ] The first line is the shop's name between `===` signs, like `=== CORNER SHOP ===`
- [ ] One line per item showing its cost, like `Apples: 6`
- [ ] A `Total:` line showing the cost of everything
- [ ] The last line is a thank-you message
- [ ] Python does all the maths — write `3 * 2`, not `6`

**Example output**

```
=== CORNER SHOP ===
Apples: 6
Bread: 6
Milk: 4
Total: 16
Thank you for shopping!
```

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
