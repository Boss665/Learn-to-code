# Lesson 02: Variables and Types

## Variables: names for values

A **variable** is a name that points to a value. You create one with `=`:

```python
name = "Sam"
age = 12
print(name, "is", age)   # Sam is 12
```

Read `=` as **"gets"**, not "equals": *`age` gets 12*.

You can change a variable later. The new value replaces the old one:

```python
score = 10
score = score + 5   # take the old score, add 5, store it back
print(score)        # 15
```

### Naming rules

- Letters, digits and `_` only, and it can't start with a digit: `total_2` ✅, `2total` ❌
- Case matters: `Age` and `age` are different variables.
- Python style uses `lower_case_with_underscores`.
- Pick names that say what the value means: `price` beats `p`.

## Types: what kind of value is it?

Every value has a **type**. The four you'll use most:

| Type | Name | Examples |
|------|------|----------|
| Whole numbers | `int` | `0`, `42`, `-7` |
| Decimal numbers | `float` | `3.14`, `0.5`, `-2.0` |
| Text | `str` (string) | `"hi"`, `'Python'`, `""` |
| True / false | `bool` (boolean) | `True`, `False` |

Ask Python with `type()`:

```python
print(type(42))       # <class 'int'>
print(type(3.14))     # <class 'float'>
print(type("hi"))     # <class 'str'>
print(type(True))     # <class 'bool'>
```

## Maths with numbers

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `+` | add | `7 + 2` | `9` |
| `-` | subtract | `7 - 2` | `5` |
| `*` | multiply | `7 * 2` | `14` |
| `/` | divide | `7 / 2` | `3.5` (always a `float`) |
| `//` | whole-number divide | `7 // 2` | `3` |
| `%` | remainder | `7 % 2` | `1` |
| `**` | power | `7 ** 2` | `49` |

Long decimals can be tidied up with `round(number, digits)`:

```python
print(10 / 3)             # 3.3333333333333335
print(round(10 / 3, 2))   # 3.33
```

## Working with strings

Join strings with `+`, repeat them with `*`:

```python
first = "Ada"
last = "Lovelace"
full = first + " " + last
print(full)          # Ada Lovelace
print("ha" * 3)      # hahaha
print(len(full))     # 12  (len counts characters, including the space)
```

### f-strings: the easy way to build text

Put `f` before the quotes, and anything in `{}` gets filled in:

```python
item = "apples"
count = 3
print(f"I have {count} {item}")   # I have 3 apples
```

## Mixing types

You **can't** add a string and a number directly:

```python
age = 12
print("Age: " + age)   # TypeError: can only concatenate str (not "int") to str
```

Convert first, using the type's name like a function:

```python
print("Age: " + str(age))   # Age: 12
print(int("5") + 1)         # 6
print(float("2.5") * 2)     # 5.0
```

## Getting input from the user

`input()` asks the user to type something. It **always** gives back a string:

```python
name = input("What's your name? ")
years = int(input("How old are you? "))   # convert to int to do maths
print(f"Hi {name}! Next year you'll be {years + 1}.")
```

## Booleans

Comparisons produce `True` or `False`:

```python
print(5 > 3)          # True
print(5 == 3)         # False   (== checks equality; = assigns!)
print(5 != 3)         # True    (!= means "not equal")
print("a" == "a")     # True
```

You'll use these heavily in Unit 2 to make decisions.

## Practice

### ✏️ Mini practices

Open `exercises.py`. This time you fill in **variables** instead of printing:
replace each `None` with your answer.

### 🏋️ Larger practice: Tip calculator

Open `practice.py` and write a program that helps a group split a restaurant bill.

**Requirements**

- [ ] Ask for three things, **in this order**, using `input()`:
  1. the bill amount (it may have decimals, like `42.50`)
  2. the tip percentage (like `15`)
  3. the number of people
- [ ] Print a `Tip:` line with the tip amount
- [ ] Print a `Total:` line with the bill plus the tip
- [ ] Print an `Each person pays:` line with the total split evenly
- [ ] Use f-strings for the output lines

**Example run** (the user typed `50`, `20` and `4`)

```
Bill amount: 50
Tip percentage: 20
Number of people: 4
Tip: 10.0
Total: 60.0
Each person pays: 15.0
```

> **Hint:** a 20% tip on a bill is `bill * 20 / 100`.
> Remember `input()` always gives you a string, so convert it first.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
