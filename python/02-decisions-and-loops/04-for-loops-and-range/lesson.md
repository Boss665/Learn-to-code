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

## What a `for` loop really does

There's no magic in a `for` loop. This:

```python
for letter in "cat":
    print(letter.upper())
```

does exactly the same as writing out:

```python
letter = "c"
print(letter.upper())
letter = "a"
print(letter.upper())
letter = "t"
print(letter.upper())
```

```
C
A
T
```

Each time round, the loop puts the next item into the loop variable and runs
the block once. The loop variable is a normal variable, so it still exists after
the loop, holding the **last** item:

```python
for number in range(1, 4):
    print(number)
print("After the loop, number is", number)
```

```
1
2
3
After the loop, number is 3
```

## How many times will it loop?

`range(start, stop)` gives you `stop - start` numbers. So `range(1, 10)` gives
**9** numbers, 1 to 9, not 10. You can check with `len`:

```python
print(len(range(1, 10)))     # 9
print(len(range(1, 11)))     # 10
print(len(range(10)))        # 10
```

A handy rule: to count from `a` up to **and including** `b`, use
`range(a, b + 1)`.

## Inside the loop or after it?

Indentation decides whether a line runs **every time round** or **once, after
the loop**. These two programs differ by just four spaces:

```python
total = 0
for number in range(1, 4):
    total += number
    # indented: this print is INSIDE the loop, so it runs every time round
    print(total)
```

```
1
3
6
```

```python
total = 0
for number in range(1, 4):
    total += number
# not indented: this print is AFTER the loop, so it runs once
print(total)
```

```
6
```

Ask yourself: *do I want to see this every time round, or only the final
answer?*

## Worked example: FizzBuzz

FizzBuzz is a famous little puzzle that combines everything from this unit.

**The problem:** for the numbers 1 to 15, print `Fizz` for multiples of 3,
`Buzz` for multiples of 5, and `FizzBuzz` for multiples of **both**. Print every
other number as it is.

**Step 1: the loop.** "For the numbers 1 to 15" means a `for` loop over
`range(1, 16)`, because the stop number isn't included.

**Step 2: the decision.** Each number gets exactly **one** of four outputs, so
that's an `if` / `elif` / `elif` / `else` chain.

**Step 3: the order.** 15 is a multiple of 3 **and** of 5. If we checked
"multiple of 3" first, 15 would print `Fizz`, and the `elif`s would be skipped.
So the most specific check, "both", has to go first.

```python
for number in range(1, 16):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
    elif number % 3 == 0:
        print("Fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:
        print(number)
```

```
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

**Step 4: check it.** Look at the tricky numbers: 3 (Fizz), 5 (Buzz), 15
(FizzBuzz), and a plain one like 7. They're all right.

## Common mistakes

**Forgetting that `range` starts at 0.** `range(5)` gives 0, 1, 2, 3, 4. If you
want 1 to 5, use `range(1, 6)`.

**Looping over a number instead of a range.** A number isn't a collection of
things, so you can't loop over it:

```python
for i in 10:
    print(i)
```

```
TypeError: 'int' object is not iterable
```

("Iterable" means "something you can loop over".) Fix it with `range(10)`.

**Using the whole thing instead of the loop variable.** Inside the loop, the
current item is in the **loop variable**, not the original string:

```python
word = "hey"
for letter in word:
    # BUG: this prints the whole word each time, not the letter
    print(word)
```

```
hey
hey
hey
```

Use `print(letter)` instead.

**Resetting a counter inside the loop.** Just like with `while`, set your
total or counter to 0 **before** the loop, not inside it.

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
for i in range(2, 9, 3):
    print(i)
```

<details>
<summary>Answer</summary>

```
2
5
8
```

Start at 2, go up in steps of 3, and stop **before** 9.

</details>

**2.** What does this print?

```python
count = 0
for letter in "Mississippi":
    if letter == "s":
        count += 1
print(count)
```

<details>
<summary>Answer</summary>

```
4
```

</details>

**3.** What does this print?

```python
result = ""
for number in range(3):
    result += str(number)
print(result)
```

<details>
<summary>Answer</summary>

```
012
```

`range(3)` is 0, 1, 2. Each one is turned into a string and added on the end.

</details>

**4.** What does this print? How many stars in total?

```python
for row in range(3):
    for column in range(4):
        print("*", end="")
    print()
```

<details>
<summary>Answer</summary>

```
****
****
****
```

12 stars: the inner loop prints 4 stars, and the outer loop runs it 3 times.
The empty `print()` ends each row.

</details>

## Summary

- `for item in something:` runs the block once for each item, putting the item
  in the loop variable each time.
- A string is a sequence of characters, so you can loop over it.
- `range(stop)`, `range(start, stop)` and `range(start, stop, step)` make
  sequences of numbers. They stop **before** `stop`.
- `range(a, b + 1)` counts from `a` to `b` inclusive.
- Indentation decides whether a line is inside the loop (runs every time) or
  after it (runs once).
- `.isupper()`, `.islower()`, `.isdigit()` and `.isalpha()` tell you what kind
  of character you have.
- `break` and `continue` work in `for` loops too.
- Use `for` when you're going through every item of something; use `while`
  when you're waiting for something to happen.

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
