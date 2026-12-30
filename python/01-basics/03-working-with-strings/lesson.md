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

### How long is a slice?

A slice `word[start:stop]` has `stop - start` characters, so `word[2:5]` is
3 characters long. That's why `stop` isn't included: `word[:3]` is exactly the
first 3 characters, and `word[3:]` is everything after them, with no overlap:

```python
word = "Python"
print(word[:3] + word[3:])    # Python
```

Unlike indexing, slicing never crashes. If you go past the end, you just get
whatever is there:

```python
word = "Python"
print(word[2:100])    # thon
print(word[10:20])    # (an empty string, so nothing shows)
```

### You can't change a character

Because strings can't be changed, you can't replace one character in place:

```python
word = "Python"
word[0] = "J"
```

```
TypeError: 'str' object does not support item assignment
```

Instead, build a **new** string from the parts you want, and store it:

```python
word = "Python"
word = "J" + word[1:]
print(word)    # Jython
```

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

## Worked example: an email address from a name

**The problem:** a company makes email addresses like
`ada.lovelace@example.com` from people's names. Turn a name, typed however the
person likes, into their email address.

**Step 1: break it into small steps.** Clean the name up, split it into the
first and last name, then glue them together in the right pattern.

**Step 2: clean up.** Remove the spaces at the ends, and make it lower case:

```python
name = "  Ada Lovelace "
clean = name.strip().lower()
print(clean)    # ada lovelace
```

**Step 3: find where to split.** The first and last names are separated by a
space, and `.find()` tells us its index:

```python
space = clean.find(" ")
print(space)    # 3
```

**Step 4: slice out each part.** The first name is everything **before** the
space. The last name starts one character **after** it (we don't want the space
itself):

```python
first = clean[:space]
last = clean[space + 1:]
print(first)    # ada
print(last)     # lovelace
```

**Step 5: put it together** with an f-string:

```python
email = f"{first}.{last}@example.com"
print(email)    # ada.lovelace@example.com
```

That's five small steps, each easy to check with a `print`. When you're stuck
on a problem, breaking it down like this almost always helps.

There's often more than one way to do something. Here's a shorter version
that swaps the space for a dot with `.replace()`:

```python
name = "  Ada Lovelace "
email = name.strip().lower().replace(" ", ".") + "@example.com"
print(email)    # ada.lovelace@example.com
```

Both work. The first one is longer, but it gives you `first` and `last` as
separate variables, which is handy if you need them for something else.

## Common mistakes

**Forgetting to store the result.** String methods give you a **new** string;
they don't change the old one. On its own line, the result is thrown away:

```python
name = "ada"
name.upper()       # makes "ADA", then throws it away
print(name)        # ada
```

Store it: `name = name.upper()`.

**Getting a method name's capitals wrong.** Method names are lower case, and
Python is case-sensitive:

```python
name = "ada"
print(name.Upper())
```

```
AttributeError: 'str' object has no attribute 'Upper'. Did you mean: 'upper'?
```

**Forgetting the `()`.** `name.upper` without brackets doesn't run the method.
Printing it shows something like `<built-in method upper of str object at
0x...>` instead of the text you wanted. Add the brackets: `name.upper()`.

**Forgetting the `f` in an f-string.** Without the `f`, the curly brackets are
just printed as they are:

```python
name = "Ada"
print("Hello, {name}!")     # Hello, {name}!
print(f"Hello, {name}!")    # Hello, Ada!
```

**Indexing past the end, or into an empty string.** An empty string has no
first character, so `[0]` crashes. This can happen if the user just presses
Enter when `input()` asks them something:

```python
name = ""
print(name[0])
```

```
IndexError: string index out of range
```

In Unit 2 you'll learn how to check for this before it happens.

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
word = "banana"
print(word[1:4])
print(word[-2:])
```

<details>
<summary>Answer</summary>

```
ana
na
```

`[1:4]` is indexes 1, 2 and 3 (stopping before 4). `[-2:]` is the last two
characters.

</details>

**2.** What does this print?

```python
s = "Hi"
s.upper()
print(s)
```

<details>
<summary>Answer</summary>

```
Hi
```

`s.upper()` made a new string, `"HI"`, but it wasn't stored anywhere, so `s`
didn't change.

</details>

**3.** What does this print?

```python
print("ab" * 3 + "!")
```

<details>
<summary>Answer</summary>

```
ababab!
```

`*` happens before `+`, so `"ab"` is repeated 3 times first, then `"!"` is
added.

</details>

**4.** What do these print?

```python
print(f"{2 / 3:.2f}")
print(f"[{'ok':>5}]")
```

<details>
<summary>Answer</summary>

```
0.67
[   ok]
```

`:.2f` rounds to 2 decimal places. `:>5` right-aligns the text in a space
5 characters wide, so `ok` gets 3 spaces in front.

</details>

## Summary

- Each character in a string has an **index**, starting at 0. Negative indexes
  count from the end: `word[-1]` is the last character.
- `word[start:stop]` slices out part of a string. `stop` isn't included, so the
  slice is `stop - start` characters long. `word[::-1]` reverses it.
- Strings can't be changed: methods and slices give you a **new** string, so
  store the result.
- Useful methods: `.strip()`, `.upper()`, `.lower()`, `.title()`,
  `.replace()`, `.count()`, `.find()`, `.startswith()`, `.endswith()`.
- `"cat" in text` checks whether some text appears inside another string.
- `\n` is a new line, `\t` is a tab, and triple quotes make multi-line strings.
- Format specs in f-strings: `{price:.2f}` (decimal places), `{big:,}`
  (thousands separators), `{text:<10}`, `{text:>10}` and `{text:^10}`
  (alignment).
- Clean user input straight away: `input(...).strip()`.
- Break a big problem into small steps, and check each one with `print`.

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
