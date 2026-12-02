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

Run it from a terminal in the same folder:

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

## Exercises

Open `exercises.py`. Each exercise is a small function with a `TODO`.
Replace the `TODO` line with your code, then run:

```bash
python check.py
```

Keep going until every exercise says `PASS`.

> **Why functions?** Your exercises are wrapped in `def ...:` so the checker
> can test them. You'll learn how functions work in Module 4 (Functions) — for now, just
> write your code where it says `TODO`, indented the same way.
