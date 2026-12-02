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
if day == "Saturday" or day == "Sunday":   # correct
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
