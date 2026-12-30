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

### Maths follows the usual order

Python does maths in the same order you learned at school: brackets first, then
`*` and `/`, then `+` and `-`. Operations at the same level go from left to
right.

```python
print(2 + 3 * 4)      # 14   (3 * 4 first, then add 2)
print((2 + 3) * 4)    # 20   (brackets first: 5 * 4)
print(10 - 4 - 3)     # 3    (left to right: 10 - 4 is 6, then 6 - 3)
```

When you're not sure, add brackets. They never hurt, and they make your
meaning clear to anyone reading your code.

## Top to bottom, one line at a time

Python runs your file in order, finishing each line before it starts the next.
That also means that when Python hits an error, every line **before** it has
already run, and nothing **after** it runs:

```python
print("Apples")
print("Pears")
print(Bananas)
print("Plums")
```

```
Apples
Pears
NameError: name 'Bananas' is not defined
```

`Apples` and `Pears` printed. Then line 3 failed (`Bananas` has no quotes, so
Python looked for a name it doesn't know), and the program stopped, so `Plums`
never printed. When a program stops part-way through, the last thing it printed is a
good clue to where the problem is.

## Reading errors

Errors are normal — every programmer sees them all day. Python tells you the
**line number** and the **kind of error**. Read the last line first:

```
  File "hello.py", line 1
    print("Hello)
          ^
SyntaxError: unterminated string literal (detected at line 1)
```

Here's how to read it, from the bottom up:

- **`SyntaxError`** is the kind of error. A *syntax* error means Python couldn't
  even understand the code: something is mistyped, like a missing quote or
  bracket.
- **`unterminated string literal`** is the details. A "string literal" is text
  in quotes, and "unterminated" means it never ended: the closing `"` is missing.
- **`line 1`** and the **`^`** arrow show where Python noticed the problem.
  The arrow points at the `"` that started the string that was never closed.

So: on line 1, a string was started but never closed (missing `"`).

The other kind of error you'll meet early on is a **`NameError`**, like the one
in the last section. It means Python found a name it doesn't recognise:
usually a typo, or text that's missing its quotes.

## Worked example: minutes in a week

Let's write a small program from start to finish.

**The problem:** how many minutes are there in a week? Print a short report.

**Step 1: work it out in words.** There are 60 minutes in an hour, 24 hours in
a day and 7 days in a week. So a day is 60 × 24 minutes, and a week is
60 × 24 × 7 minutes.

**Step 2: let Python do the maths, and label the output.**

```python
print("Minutes in an hour:", 60)
print("Minutes in a day:", 60 * 24)
print("Minutes in a week:", 60 * 24 * 7)
```

```
Minutes in an hour: 60
Minutes in a day: 1440
Minutes in a week: 10080
```

**Why not just type `10080`?** Because then nobody, including you next week,
could see where it came from. `60 * 24 * 7` shows the working, and if one of
the numbers were wrong, you could spot it and fix it. That's why the practice
below asks you to let Python do the maths.

## Common mistakes

These are the errors beginners see most. Each one shows the code, the last line
of the error, and how to fix it.

**A missing closing quote.** Every string needs a quote at both ends:

```python
print("Hello)
```

```
SyntaxError: unterminated string literal (detected at line 1)
```

**Quotes that don't match.** A string that starts with `"` must end with `"`,
and one that starts with `'` must end with `'`:

```python
print("Hello')
```

```
SyntaxError: unterminated string literal (detected at line 1)
```

**A missing closing bracket.**

```python
print("Hello"
```

```
SyntaxError: '(' was never closed
```

**A capital letter in `print`.** Python is case-sensitive: `Print` and `print`
are different names. Python even suggests the fix:

```python
Print("Hello")
```

```
NameError: name 'Print' is not defined. Did you mean: 'print'?
```

**A space at the start of a line.** Spaces at the start of a line mean
something to Python (you'll see what in Unit 2), so don't add them by accident:

```python
 print("Hello")
```

```
IndentationError: unexpected indent
```

## Check your understanding

Work out the answer in your head **before** you open it. Then try it.

**1.** What do these two lines print?

```python
print("2 + 3")
print(2 + 3)
```

<details>
<summary>Answer</summary>

```
2 + 3
5
```

With quotes it's text, printed exactly. Without quotes it's maths, worked out
first.

</details>

**2.** What does this print?

```python
print("I have", 3, "cats")
```

<details>
<summary>Answer</summary>

```
I have 3 cats
```

`print` puts a space between each of the things you give it.

</details>

**3.** What does this print?

```python
print(10 / 2)
```

<details>
<summary>Answer</summary>

```
5.0
```

Not `5`! Dividing with `/` always gives a decimal number, even when the answer
is whole. You'll find out more in Lesson 02.

</details>

**4.** What does this print?

```python
# print("Line A")
print("Line B")  # print("Line C")
```

<details>
<summary>Answer</summary>

```
Line B
```

Everything after a `#` is a comment, so `Line A` and `Line C` are ignored.

</details>

**5.** What does this print?

```python
print((8 - 2) * 3)
```

<details>
<summary>Answer</summary>

```
18
```

Brackets first: `8 - 2` is 6, then `6 * 3` is 18. Without the brackets,
`8 - 2 * 3` would be 2.

</details>

## Summary

- A program is a list of instructions. Python runs them top to bottom, one line
  at a time.
- `print(...)` shows things on the screen. Give it several things, separated by
  commas, and it puts spaces between them.
- Text in quotes is a **string** and is printed exactly. Without quotes, Python
  works out the maths or looks up the name.
- `#` starts a comment, which Python ignores.
- `+`, `-`, `*` and `/` do maths, in the usual order. Brackets go first.
- When there's an error, read the **last line** first: it tells you the kind of
  error. The line number and `^` show where to look.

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
