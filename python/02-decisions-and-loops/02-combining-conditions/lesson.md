# Unit 2, Lesson 02: Combining Conditions

Real decisions often depend on more than one thing: *you can drive if you're
old enough **and** you have a licence*. Python has three words for combining
conditions: `and`, `or` and `not`.

## `and`: both must be true

```python
age = 20
has_licence = True

if age >= 17 and has_licence:
    print("You can drive.")
```

`a and b` is `True` only when **both** sides are `True`:

| `a` | `b` | `a and b` |
|-----|-----|-----------|
| `True` | `True` | `True` |
| `True` | `False` | `False` |
| `False` | `True` | `False` |
| `False` | `False` | `False` |

## `or`: at least one must be true

```python
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("It's the weekend!")
```

`a or b` is `True` when **either** side (or both) is `True`:

| `a` | `b` | `a or b` |
|-----|-----|----------|
| `True` | `True` | `True` |
| `True` | `False` | `True` |
| `False` | `True` | `True` |
| `False` | `False` | `False` |

### A very common bug

This looks right, but it isn't:

```python
day = "Tuesday"

if day == "Saturday" or "Sunday":     # BUG!
    print("It's the weekend!")         # prints, even on Tuesday
```

Python reads this as `(day == "Saturday") or ("Sunday")`. The right-hand side
is just the string `"Sunday"`, which Python treats as true (see
*Truthiness* below), so the whole condition is always true.
Each side of `or` must be a complete comparison:

```python
day = "Tuesday"

if day == "Saturday" or day == "Sunday":   # correct
    print("It's the weekend!")
else:
    print("It's a weekday.")
```

```
It's a weekday.
```

## `not`: flip it

`not` turns `True` into `False` and `False` into `True`:

```python
is_raining = False

if not is_raining:
    print("Let's go for a walk.")
```

| `a` | `not a` |
|-----|---------|
| `True` | `False` |
| `False` | `True` |

## Mixing them

You can combine as many as you like:

```python
age = 15
with_adult = False
is_member = True

if (age >= 16 or with_adult) and is_member:
    print("Come in!")
else:
    print("Sorry, not today.")
```

```
Sorry, not today.
```

When you mix `and` and `or`, Python does `not` first, then `and`, then `or`
(a bit like `*` before `+` in maths). That's easy to forget, so **use
parentheses** to make the order clear, as above.

## Checking a range

To check that a number is between two values, you could write:

```python
score = 75
print(score >= 0 and score <= 100)   # True
```

Python also lets you **chain** comparisons, which reads just like maths:

```python
print(0 <= score <= 100)    # True
print(13 <= 12 <= 19)       # False
```

## Truthiness

An `if` doesn't need an actual `True` or `False`. Python treats some values as
false and everything else as true:

| Treated as `False` | Treated as `True` |
|--------------------|-------------------|
| `0`, `0.0` | any other number |
| `""` (an empty string) | any other string, even `" "` or `"False"` |
| `False` | `True` |

This gives a neat way to check whether the user typed anything:

```python
name = input("Name: ").strip()

if name:
    print(f"Hello, {name}!")
else:
    print("You didn't type a name.")
```

Use `bool()` to see how Python would treat a value:

```python
print(bool(0))        # False
print(bool(42))       # True
print(bool(""))       # False
print(bool("hi"))     # True
```

## Storing a condition in a variable

A long condition is easier to read if you give its parts names:

```python
age = 70
is_student = False

is_senior = age >= 65
gets_discount = is_senior or is_student

if gets_discount:
    print("You get a discount!")
```

## Simplify nested `if`s

Last lesson you saw an `if` inside an `if`. When the inner `if` has no `else`,
`and` usually says the same thing more simply:

```python
has_ticket = True
age = 14

# Nested
if has_ticket:
    if age >= 12:
        print("Enjoy the film!")

# Same thing with and
if has_ticket and age >= 12:
    print("Enjoy the film!")
```

## Step by step: working out a combined condition

When a condition looks complicated, work it out the way Python does: replace
each comparison with `True` or `False`, then simplify, starting inside the
brackets.

A theme park ride has this rule: *you must be at least 120 cm tall, **and**
either be 8 or older **or** have an adult with you.*

```python
height = 125
age = 7
with_adult = True

if height >= 120 and (age >= 8 or with_adult):
    print("You can ride!")
else:
    print("Sorry, not this time.")
```

```
You can ride!
```

Here's how Python gets there:

```
height >= 120 and (age >= 8 or with_adult)
True          and (False    or True)
True          and True
True
```

Now change `with_adult` to `False`:

```
height >= 120 and (age >= 8 or with_adult)
True          and (False    or False)
True          and False
False
```

So it prints `Sorry, not this time.` Doing this on paper is the best way to
find out why a condition isn't doing what you expected.

## Python stops as soon as it knows the answer

Python works out `and` and `or` from **left to right**, and stops as soon as
the answer is certain:

- `False and ...` must be `False`, whatever comes next, so Python doesn't even
  look at the right-hand side.
- `True or ...` must be `True`, so again the right-hand side is skipped.

This is called **short-circuiting**, and it's useful for guarding against
errors. An empty string has no first character, so `name[0]` would crash. Put
a check on the left to protect it:

```python
name = ""

if len(name) > 0 and name[0] == "A":
    print("Your name starts with A.")
else:
    print("Your name doesn't start with A.")
```

```
Your name doesn't start with A.
```

Because `len(name) > 0` is `False`, Python never tries `name[0]`. Swap the two
sides, and it crashes:

```python
name = ""

if name[0] == "A" and len(name) > 0:
    print("Your name starts with A.")
```

```
IndexError: string index out of range
```

## Flipping a whole condition

Sometimes it's easier to say what you **don't** want. These two lines ask the
same question, "is this age outside the teenage years?":

```python
age = 25
print(not (13 <= age <= 19))    # True
print(age < 13 or age > 19)     # True
```

Notice that when you flip a condition, `and` becomes `or` (and the other way
round), and each comparison flips too:

| Condition | Flipped |
|-----------|---------|
| `age >= 13 and age <= 19` | `age < 13 or age > 19` |
| `is_raining or is_cold` | `not is_raining and not is_cold` |

Use whichever version reads more naturally.

## Common mistakes

**Each side of `or` needs a full comparison.** You saw this above:
`if day == "Saturday" or "Sunday":` is always true. It's the most common
`or` bug of all, so check for it first.

**Using `and` when you mean `or`.** No number can be both less than 1 **and**
more than 100, so this condition can never be true:

```python
guess = 150

if guess < 1 and guess > 100:     # BUG: should be or
    print("Out of range!")
else:
    print("That's fine.")
```

```
That's fine.
```

A quick test: read the condition aloud. *"If the guess is less than 1 and more
than 100"* is clearly impossible. Use `or`.

**Forgetting brackets.** Without brackets, `and` is worked out before `or`,
which may not be what you meant:

```python
is_member = False
age = 10
with_adult = True

if is_member and age >= 18 or with_adult:     # BUG: needs brackets
    print("Come in!")
else:
    print("Members only.")
```

```
Come in!
```

Python read it as `(is_member and age >= 18) or with_adult`, so anyone with an
adult got in, member or not. The rule was meant to be
`is_member and (age >= 18 or with_adult)`.

**Forgetting that text is truthy.** Any non-empty string counts as `True`,
even `"no"` or `"False"`:

```python
answer = "no"

if answer:
    print("This runs, because answer isn't empty!")
```

```
This runs, because answer isn't empty!
```

To check what the user actually said, compare it: `if answer == "yes":`.

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
x = 7
print(x > 5 or x < 0)
print(x > 5 and x < 0)
print(not x > 5)
```

<details>
<summary>Answer</summary>

```
True
False
False
```

`x > 5` is `True` and `x < 0` is `False`. With `or`, one `True` is enough.
With `and`, both must be `True`. And `not True` is `False`.

</details>

**2.** What does this print?

```python
has_key = False
knows_code = True
door_open = has_key or knows_code
print(door_open)
print(not door_open)
```

<details>
<summary>Answer</summary>

```
True
False
```

</details>

**3.** What's wrong with this line, and how would you fix it?

```python
colour = "green"
if colour == "red" or "blue":
    print("That's red or blue.")
```

<details>
<summary>Answer</summary>

```
That's red or blue.
```

It prints even though the colour is green, because `"blue"` on its own counts
as `True`. Fix: `if colour == "red" or colour == "blue":`

</details>

**4.** For which ages is `age < 13 or age > 19` **False**?

<details>
<summary>Answer</summary>

For 13, 14, 15, 16, 17, 18 and 19: exactly the teenage years. For those ages,
both sides of the `or` are `False`.

</details>

## Summary

- `a and b` is `True` only if **both** are true.
- `a or b` is `True` if **at least one** is true.
- `not a` flips `True` and `False`.
- Each side of `and` / `or` must be a complete condition:
  `day == "Sat" or day == "Sun"`, not `day == "Sat" or "Sun"`.
- Python works out `not`, then `and`, then `or`. Use brackets to make your
  meaning clear.
- Python stops as soon as it knows the answer (short-circuiting), so you can
  put a safety check on the left of an `and`.
- Empty strings and `0` count as `False`; other values count as `True`.
- `0 <= x <= 100` checks a range in one go.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. Most of these are
a single expression using `and`, `or` or `not`; you don't always need a
full `if`.

### 🏋️ Larger practice: Cinema tickets

Open `practice.py` and write a program that works out the price of a cinema
ticket.

**Requirements**

- [ ] Ask for three things, **in this order**, using `input()`:
  1. the person's age (a whole number)
  2. whether they have a student card (`yes` or `no`)
  3. the day of the week (like `Tuesday`)
- [ ] Clean the second and third answers: remove spaces from both ends and make
  them lower case.
- [ ] A student-card answer of `yes` **or** `y` counts as yes. Anything else
  counts as no.
- [ ] Work out the price, in dollars, with these rules (checked in this order):

  | Who | Price |
  |-----|-------|
  | Under 3 | `0` (free) |
  | 3 to 12 | `6` |
  | 65 and over | `7` |
  | 13 to 64 with a student card | `8` |
  | Everyone else | `12` |

- [ ] On a **Tuesday**, every ticket that isn't free costs `2` dollars less.
- [ ] Print `Ticket price: $` followed by the price, like `Ticket price: $8`.

**Example run** (the user typed `20`, `Y` and `  tuesday `)

```
Age: 20
Student card? (yes/no): Y
Day:   tuesday
Ticket price: $6
```

> **Hint:** work out the normal price with an `if`/`elif` chain first. Then use
> a separate `if` with `and` for the Tuesday discount.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
