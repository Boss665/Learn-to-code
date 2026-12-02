# Lesson 03: Working with Strings

Programs spend a lot of time handling text: names, messages, passwords,
file names. In this lesson you'll learn to pull strings apart, clean them up
and format them nicely.

## Strings are sequences of characters

Every character in a string has a position, called its **index**.
Python starts counting at **0**:

```
 P   y   t   h   o   n
 0   1   2   3   4   5      ← index from the start
-6  -5  -4  -3  -2  -1      ← index from the end
```

Use square brackets to get one character:

```python
word = "Python"
print(word[0])    # P
print(word[3])    # h
print(word[-1])   # n   (negative numbers count from the end)
print(len(word))  # 6
```

Asking for an index that doesn't exist is an error:

```python
print(word[10])   # IndexError: string index out of range
```

## Slicing: getting part of a string

`word[start:stop]` gives you the characters from `start` up to, **but not
including**, `stop`:

```python
word = "Python"
print(word[0:3])   # Pyt
print(word[2:5])   # tho
print(word[:2])    # Py      (leave out start → from the beginning)
print(word[2:])    # thon    (leave out stop  → to the end)
print(word[-3:])   # hon     (the last three characters)
print(word[::-1])  # nohtyP  (a step of -1 walks backwards)
```

Strings can't be changed in place. Slicing (and every method below) gives you
a **new** string; the original stays the same.

## String methods

A **method** is a function that belongs to a value. You call it with a dot:

```python
name = "  ada LOVELACE  "

print(name.strip())          # "ada LOVELACE"   removes spaces at both ends
print(name.upper())          # "  ADA LOVELACE  "
print(name.lower())          # "  ada lovelace  "
print(name.strip().title())  # "Ada Lovelace"   capitalises each word
```

You can **chain** methods, as in the last line: `strip()` runs first, then
`title()` runs on its result.

More handy methods:

| Method | What it does | Example | Result |
|--------|--------------|---------|--------|
| `.replace(old, new)` | swaps text | `"I like cats".replace("cats", "dogs")` | `"I like dogs"` |
| `.count(text)` | how many times text appears | `"banana".count("a")` | `3` |
| `.find(text)` | index where text first appears (`-1` if missing) | `"banana".find("n")` | `2` |
| `.startswith(text)` | does it start with text? | `"Python".startswith("Py")` | `True` |
| `.endswith(text)` | does it end with text? | `"photo.jpg".endswith(".jpg")` | `True` |
| `.capitalize()` | first letter upper, rest lower | `"hELLO".capitalize()` | `"Hello"` |

## Checking for text with `in`

```python
print("cat" in "concatenate")   # True
print("dog" in "concatenate")   # False
```

## Special characters

A backslash `\` starts an **escape sequence**: a way to type characters that
are hard to type directly.

```python
print("Line one\nLine two")   # \n is a new line
print("Name:\tAda")           # \t is a tab
print("She said \"hi\"")      # \" is a quote inside a string
```

Triple quotes let a string span several lines:

```python
poem = """Roses are red,
Violets are blue,
Python is fun."""
print(poem)
```

## Formatting with f-strings

You met f-strings in Lesson 02. Add a **format spec** after a colon inside
`{}` to control how values look:

```python
price = 3.5
print(f"Price: ${price:.2f}")     # Price: $3.50   (2 decimal places)

big = 1234567
print(f"{big:,}")                 # 1,234,567      (thousands separators)

print(f"[{'hi':<6}]")             # [hi    ]       (left-align in 6 spaces)
print(f"[{'hi':>6}]")             # [    hi]       (right-align)
print(f"[{'hi':^6}]")             # [  hi  ]       (centre)
```

Combine this with `*` from Lesson 02 to draw neat borders:

```python
title = "MENU"
print("=" * 20)
print(f"{title:^20}")
print("=" * 20)
```

```
====================
        MENU
====================
```

## Cleaning up user input

People type messy things: extra spaces, random capitals. Clean input up
straight away:

```python
city = input("Where do you live? ").strip().title()
print(f"Hello from {city}!")
```

If the user types `   new YORK  `, this prints `Hello from New York!`.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer.

### 🏋️ Larger practice: Username generator

Open `practice.py` and write a program that creates a username for a new
user of a website.

**Requirements**

- [ ] Ask for three things, **in this order**, using `input()`:
  1. first name
  2. last name
  3. year of birth (like `1906`)
- [ ] Clean the answers: remove spaces from both ends of each
- [ ] Print `Full name:` followed by the name in Title Case
- [ ] Print `Initials:` followed by the two initials, upper case, each followed by a dot
- [ ] Print `Username:` followed by:
  the **first 3 letters** of the first name + the **whole** last name +
  the **last 2 digits** of the birth year, all in lower case
- [ ] Print how many letters are in the person's first and last name together,
  like `Your name has 11 letters.`

**Example run** (the user typed `  grace `, `HOPPER` and `1906`)

```
First name:   grace 
Last name: HOPPER
Year of birth: 1906
Full name: Grace Hopper
Initials: G.H.
Username: grahopper06
Your name has 11 letters.
```

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
