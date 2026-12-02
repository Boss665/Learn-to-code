# Unit 2, Lesson 04: `for` Loops and `range`

A `while` loop keeps going until a condition changes. A `for` loop is simpler:
it goes through a collection of things **one at a time**, and stops when
there are none left.

## Looping over a string

A string is a sequence of characters, so a `for` loop can visit each one:

```python
for letter in "cat":
    print(letter)
```

```
c
a
t
```

Read it as *"for each letter in "cat", print the letter"*.
`letter` is a variable that the loop sets for you: `"c"` the first time round,
then `"a"`, then `"t"`. You can call it anything you like.

Compare it with the same thing using `while`:

```python
word = "cat"
index = 0
while index < len(word):
    print(word[index])
    index += 1
```

The `for` loop does the counting for you, so there's no index to forget to
increase and no chance of an infinite loop.

## `range`: looping over numbers

`range` produces a sequence of whole numbers to loop over:

```python
for number in range(5):
    print(number, end=" ")     # 0 1 2 3 4
```

Like slicing, `range` starts at 0 and stops **before** the number you give it.
`range(5)` gives 5 numbers: 0 to 4.

You can also give a start, and a step:

| Code | Numbers |
|------|---------|
| `range(5)` | `0 1 2 3 4` |
| `range(1, 6)` | `1 2 3 4 5` |
| `range(2, 11, 2)` | `2 4 6 8 10` |
| `range(10, 0, -1)` | `10 9 8 7 6 5 4 3 2 1` |
| `range(5, 5)` | nothing (the loop body never runs) |

To do something a certain number of times, loop over `range` and ignore the
number:

```python
for _ in range(3):
    print("Hip hip hooray!")
```

By convention, `_` is the name for a variable you don't plan to use.

## Adding up, counting and building

All the patterns from the `while` lesson work with `for` too.

**Adding up:**

```python
total = 0
for number in range(1, 5):
    total += number
print(total)    # 10   (1 + 2 + 3 + 4)
```

**Counting** (with an `if` inside the loop):

```python
count = 0
for letter in "banana":
    if letter == "a":
        count += 1
print(count)    # 3
```

**Building a string:**

```python
shout = ""
for letter in "hello":
    shout += letter.upper() + "!"
print(shout)    # H!E!L!L!O!
```

## What kind of character is it?

These string methods are very handy when looping over text. Each returns
`True` or `False`:

| Method | `True` when | Example | Result |
|--------|-------------|---------|--------|
| `.isupper()` | it has letters, all upper case | `"A".isupper()` | `True` |
| `.islower()` | it has letters, all lower case | `"a".islower()` | `True` |
| `.isdigit()` | it's all digits (`0`–`9`) | `"7".isdigit()` | `True` |
| `.isalpha()` | it's all letters | `"7".isalpha()` | `False` |

```python
text = "R2-D2"
digits = 0
for character in text:
    if character.isdigit():
        digits += 1
print(digits)    # 2
```

## `break` and `continue` work too

```python
# Stop at the first space
for letter in "hello world":
    if letter == " ":
        break
    print(letter, end="")    # hello
```

```python
# Skip the vowels
for letter in "python":
    if letter in "aeiou":
        continue
    print(letter, end="")    # pythn
```

## Loops inside loops

You can put a loop inside another loop. The inner loop runs **all the way
through** for each single step of the outer loop:

```python
for row in range(1, 4):
    for column in range(1, 4):
        print(row * column, end=" ")
    print()     # an empty print() just starts a new line
```

```
1 2 3 
2 4 6 
3 6 9 
```

## `for` or `while`?

| Use `for` when... | Use `while` when... |
|-------------------|---------------------|
| you're going through every item of something | you keep going until something happens |
| you know how many times to loop | you don't know how many times it will take |
| *"for each letter in the word"* | *"until the user types quit"* |

In Unit 3 you'll use `for` loops to go through **lists** of things, like a list
of names or scores.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. Use a `for`
loop for each one.

### 🏋️ Larger practice: Password checker

Open `practice.py` and write a program that checks how strong a password is.

**Requirements**

- [ ] Ask for a password with `input()`. Don't strip it: spaces count as
  characters.
- [ ] Use a `for` loop to count the uppercase letters, lowercase letters,
  digits and symbols in it. A **symbol** is any character that isn't a letter
  or a digit (so `!`, `-` and spaces are all symbols).
- [ ] Print these lines, in this order:
  - `Length:` and the number of characters
  - `Uppercase letters:` and the count
  - `Lowercase letters:` and the count
  - `Digits:` and the count
  - `Symbols:` and the count
- [ ] Give the password one point for each of these:
  - it's at least 8 characters long
  - it has at least one uppercase letter
  - it has at least one lowercase letter
  - it has at least one digit
  - it has at least one symbol
- [ ] Print `Score:` followed by the points out of 5, like `Score: 4/5`.
- [ ] Print `Strength:` followed by `Strong` for 5 points, `Medium` for 3 or 4
  points, or `Weak` for 0 to 2 points.

**Example run** (the user typed `Hello2you!`)

```
Password: Hello2you!
Length: 10
Uppercase letters: 1
Lowercase letters: 7
Digits: 1
Symbols: 1
Score: 5/5
Strength: Strong
```

> **Hint:** inside your loop, use an `if`/`elif`/`else` chain with
> `.isupper()`, `.islower()` and `.isdigit()`. Anything that's none of those
> is a symbol.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
