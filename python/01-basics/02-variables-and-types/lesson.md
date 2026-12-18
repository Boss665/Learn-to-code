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

`score = score + 5` looks impossible in maths, but remember that `=` means
"gets". Python always works out the **right-hand side first**, using the value
`score` has right now, and only then stores the answer:

1. Work out `score + 5`. `score` is currently 10, so that's `10 + 5`, which is 15.
2. Store 15 in `score`. The old 10 is forgotten.

It helps to picture a variable as a **label** stuck on a value. Assigning again
moves the label to a new value:

```
score = 10          score ──► 10

score = score + 5   score ──► 15     (10 is no longer labelled)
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

### Decimals aren't always exact

Computers store decimal numbers in binary (ones and zeros), and some decimals,
like 0.1, can't be stored exactly. Usually you won't notice, but sometimes a
tiny error shows up:

```python
print(0.1 + 0.2)              # 0.30000000000000004
print(round(0.1 + 0.2, 2))    # 0.3
```

This isn't a bug in your code, and it isn't special to Python: almost every
programming language does the same. When you show a decimal to a person, round
it or format it (you'll learn neat formatting in Lesson 03).

### `int()` chops, `round()` rounds

Turning a decimal into a whole number with `int()` simply chops off everything
after the point. It doesn't round:

```python
print(int(3.9))      # 3
print(round(3.9))    # 4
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

## Worked example: a temperature converter

Let's plan and build a small program that uses everything in this lesson.

**The problem:** convert a temperature from Celsius to Fahrenheit. The formula
is: multiply by 9, divide by 5, then add 32.

**Step 1: inputs, working, output.** Most small programs follow this pattern:

| Part | For this program |
|------|------------------|
| **Input:** what does it need? | a temperature in °C |
| **Working:** what does it work out? | `celsius * 9 / 5 + 32` |
| **Output:** what does it show? | the temperature in °F |

**Step 2: get the working right first, with a fixed value.** Typing the same
input every time you run your program gets boring, so start with a variable:

```python
celsius = 25
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C is {fahrenheit}°F")
```

```
25°C is 77.0°F
```

(It's `77.0`, not `77`, because `/` always gives a `float`.)

**Step 3: check it against answers you already know.** Water freezes at 0°C,
which is 32°F, and boils at 100°C, which is 212°F. Change `celsius` to each of
those and check the program agrees. A strange fact makes a good test, too:
-40°C is also -40°F.

**Step 4: swap in `input()`.** Now that the maths works, ask the user instead.
Remember that `input()` gives a string, so convert it. Use `float()` rather than
`int()`, so that decimals like `36.6` work too:

```python
celsius = float(input("Temperature in °C: "))
fahrenheit = celsius * 9 / 5 + 32
print(f"{celsius}°C is {fahrenheit}°F")
```

```
Temperature in °C: 100
100.0°C is 212.0°F
```

Try typing `36.6`. You'll get `97.88000000000001°F`: that's the "decimals
aren't always exact" problem from earlier! Rounding fixes it: use
`round(fahrenheit, 1)` in the f-string to get `97.9`.

Building it in small steps like this (get one part working, test it, then add
the next) is how experienced programmers work too.

## Common mistakes

**A typo in a variable name.** Python only knows the exact names you've
created. It will often suggest the one you meant:

```python
total = 5
print(totl)
```

```
NameError: name 'totl' is not defined. Did you mean: 'total'?
```

**Quotes around a variable name.** Quotes mean "this exact text", so this
prints the word `name`, not the value inside the variable:

```python
name = "Sam"
print("name")    # name
print(name)      # Sam
```

**Adding text and a number.** You saw this above: `"Age: " + 12` is a
`TypeError`. Convert with `str()`, or use an f-string.

**Using `int()` on text with a decimal point.** `int()` only understands whole
numbers written as text:

```python
print(int("3.5"))
```

```
ValueError: invalid literal for int() with base 10: '3.5'
```

Use `float("3.5")` instead. (If you really want a whole number, you can do
`int(float("3.5"))`, which gives `3`.)

**A name that starts with a digit.** Names can contain digits, but not at the
start:

```python
2total = 5
```

```
SyntaxError: invalid decimal literal
```

**Writing the assignment backwards.** The name goes on the **left** of `=`:

```python
5 = x
```

```
SyntaxError: cannot assign to literal here. Maybe you meant '==' instead of '='?
```

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
x = 5
x = x * 2
x = x - 3
print(x)
```

<details>
<summary>Answer</summary>

```
7
```

`x` goes 5 → 10 → 7. Each line uses the value `x` has at that moment.

</details>

**2.** What do these print?

```python
print(7 // 2)
print(7 % 2)
print(7 / 2)
```

<details>
<summary>Answer</summary>

```
3
1
3.5
```

7 divided by 2 is 3 whole times (`//`) with 1 left over (`%`), or 3.5
exactly (`/`).

</details>

**3.** What does this print?

```python
a = "5"
b = "3"
print(a + b)
print(int(a) + int(b))
```

<details>
<summary>Answer</summary>

```
53
8
```

`a` and `b` are strings, so `+` joins them. Convert them to numbers first if
you want to add them up.

</details>

**4.** What does this print?

```python
print(type(10 / 5))
```

<details>
<summary>Answer</summary>

```
<class 'float'>
```

`10 / 5` is `2.0`: `/` always gives a `float`, even when the answer is whole.

</details>

## Summary

- A **variable** is a name for a value: `price = 3`. Read `=` as "gets".
- Python works out the right-hand side first, so `score = score + 5` adds 5
  to the old score.
- The main types are `int` (whole numbers), `float` (decimals), `str` (text)
  and `bool` (`True` / `False`). Check with `type()`.
- Maths: `+ - * /`, plus `//` (whole-number divide), `%` (remainder) and `**`
  (power). `/` always gives a `float`.
- Decimals aren't always exact, so round them when you show them.
- Convert between types with `int()`, `float()` and `str()`. `int()` chops off
  decimals; `round()` rounds.
- `input()` always gives a string: convert it before doing maths.
- f-strings build text from values: `f"I have {count} {item}"`.
- Comparisons like `==` and `>` give `True` or `False`.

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
