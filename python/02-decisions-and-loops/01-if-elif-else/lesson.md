# Unit 2, Lesson 01: Making Decisions with `if`

So far your programs have run every line, top to bottom, every time. Real
programs make **decisions**: do this if the password is right, do that if it's
wrong. In this lesson you'll learn how.

## Comparisons, again

In Lesson 02 of Unit 1 you saw that comparisons give `True` or `False`.
Here is the full set:

| Operator | Meaning | Example | Result |
|----------|---------|---------|--------|
| `==` | equal to | `5 == 5` | `True` |
| `!=` | not equal to | `5 != 5` | `False` |
| `<` | less than | `3 < 5` | `True` |
| `>` | greater than | `3 > 5` | `False` |
| `<=` | less than or equal to | `5 <= 5` | `True` |
| `>=` | greater than or equal to | `4 >= 5` | `False` |

Remember: `=` **stores** a value, `==` **compares** two values.

## `if`: do something only when a condition is true

```python
age = 15

if age >= 13:
    print("You are a teenager or older.")

print("This line always runs.")
```

```
You are a teenager or older.
This line always runs.
```

Three things to notice:

1. The line starts with `if`, then a **condition**, then a colon `:`.
2. The lines that belong to the `if` are **indented** (moved right) by
   4 spaces. This indented group is called a **block**.
3. When the block ends, you go back to the left edge. That line runs
   whatever the condition was.

Change `age` to `10` and run it again: only the last line prints.

### Indentation matters

Python uses indentation to know which lines belong to the `if`. Forget it and
you get an error:

```python
if age >= 13:
print("Teenager")
```

```
IndentationError: expected an indented block after 'if' statement on line 1
```

Most editors indent for you when you press Enter after a `:`. Use 4 spaces.

## `else`: do something different otherwise

```python
age = 10

if age >= 13:
    print("Welcome to the teen club!")
else:
    print("Sorry, you're too young.")
```

```
Sorry, you're too young.
```

Exactly **one** of the two blocks runs, never both, never neither.
`else` has no condition of its own; it catches everything the `if` didn't.

## `elif`: more than two choices

`elif` is short for "else if". Use it to check several conditions in turn:

```python
temperature = 18

if temperature >= 30:
    print("Hot! Drink some water.")
elif temperature >= 20:
    print("Warm. T-shirt weather.")
elif temperature >= 10:
    print("Mild. Bring a jumper.")
else:
    print("Cold! Wear a coat.")
```

```
Mild. Bring a jumper.
```

Here's exactly what Python did with `temperature = 18`:

1. Is `18 >= 30`? **No**, so skip that block and try the next condition.
2. Is `18 >= 20`? **No**, so skip that block and try the next condition.
3. Is `18 >= 10`? **Yes!** Run this block: print `Mild. Bring a jumper.`
4. A branch has run, so skip **everything else** in the chain, including the
   `else`, and carry on after it.

Python checks the conditions **from the top down** and runs the block of the
**first** one that is `True`. Then it skips the rest of the chain. You can have
as many `elif`s as you like, and the `else` at the end is optional.

### Order matters

Because only the first true branch runs, put the most specific checks first.
This version has a bug:

```python
temperature = 35

if temperature >= 10:
    print("Mild.")
elif temperature >= 30:
    print("Hot!")     # never reached: 35 >= 10 was already True
```

It prints `Mild.` for 35°, because the first condition already matched.
Swapping the two branches fixes it.

## Several separate `if`s vs. one chain

Each `if` starts a **new** decision. Compare:

```python
score = 100

if score >= 50:
    print("You passed.")
if score == 100:
    print("Perfect score!")
```

```
You passed.
Perfect score!
```

Both blocks ran, because they're two separate decisions. If the second one were
an `elif`, it would be skipped, since the first branch already matched.

## Setting variables in a decision

Often you use an `if` to choose a value, then use the value later:

```python
number = 7

if number % 2 == 0:
    kind = "even"
else:
    kind = "odd"

print(f"{number} is {kind}.")   # 7 is odd.
```

(Remember `%` gives the remainder. A number is even when the remainder after
dividing by 2 is 0.)

## Comparing strings

`==` works on strings too, but it's **exact**: capitals and spaces count.

```python
answer = "Yes"
print(answer == "yes")           # False  ("Y" is not "y")
print(answer.lower() == "yes")   # True
```

So when you compare something the user typed, clean it up first:

```python
answer = input("Do you like Python? ").strip().lower()

if answer == "yes":
    print("Me too!")
else:
    print("Give it time!")
```

You can also use `in` from Unit 1 as a condition:

```python
letter = "e"

if letter in "aeiou":
    print(f"{letter} is a vowel.")
```

## Blocks inside blocks

A block can contain another `if`. This is called **nesting**. Each level is
indented 4 more spaces:

```python
has_ticket = True
age = 10

if has_ticket:
    if age >= 12:
        print("Enjoy the film!")
    else:
        print("You need an adult with you.")
else:
    print("Please buy a ticket first.")
```

```
You need an adult with you.
```

Try not to nest too deeply. In the next lesson you'll learn `and` and `or`,
which often let you write the same thing more simply.

## Worked example: planning a decision

Let's go from a problem to a program, step by step.

**The problem:** tell the user whether water is ice, liquid or steam at a given
temperature in °C. (Water freezes at 0°C and boils at 100°C.)

**Step 1: write the rules in plain words.** A table is a great way to do this:

| Temperature | State |
|-------------|-------|
| 0 or below | ice |
| above 0 and below 100 | liquid |
| 100 or above | steam |

**Step 2: choose the order of the checks.** Each branch only has to deal with
what the branches above it didn't catch. If the first check is
`temperature <= 0`, then by the time Python reaches the `elif`, it already
knows the temperature is above 0. So the `elif` only needs to check
`temperature < 100`. Whatever is left must be steam, so that's the `else`.

**Step 3: write the code.**

```python
temperature = 25

if temperature <= 0:
    state = "ice"
elif temperature < 100:
    state = "liquid"
else:
    state = "steam"

print(f"At {temperature}°C, water is {state}.")
```

```
At 25°C, water is liquid.
```

**Step 4: test it, especially at the edges.** Bugs love to hide right at the
boundaries between branches. Try a value in the middle of each branch **and**
the values either side of each boundary:

| Try | Should be | Why test it? |
|-----|-----------|--------------|
| `-5` | ice | middle of the first branch |
| `0` | ice | exactly on the first boundary |
| `1` | liquid | just past the first boundary |
| `99` | liquid | just before the second boundary |
| `100` | steam | exactly on the second boundary |
| `150` | steam | middle of the last branch |

If you'd written `temperature < 0` by mistake, then `0` would come out as
liquid. Testing only `25` would never show you that; testing `0` would.

## Common mistakes

Everyone makes these. Learning to recognise the error messages will save you a
lot of time.

**Forgetting the colon.** Every `if`, `elif` and `else` line ends with `:`.

```python
age = 15
if age >= 13
    print("Teenager")
```

```
SyntaxError: expected ':'
```

**Using `=` instead of `==`.** One `=` stores a value; it can't compare.
Python even guesses what you meant:

```python
age = 13
if age = 13:
    print("Thirteen!")
```

```
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
```

**Comparing text with a number.** `input()` always gives you a string, and
Python won't compare a string with a number:

```python
age = "15"        # text, not a number: this is what you get from input
if age >= 13:
    print("Teenager")
```

```
TypeError: '>=' not supported between instances of 'str' and 'int'
```

Fix it by converting first: `age = int(input("Age: "))`.

**Giving `else` a condition.** `else` means "everything else", so it never has
a condition. If you need one, use `elif`:

```python
age = 5
if age >= 13:
    print("Teenager")
else age < 13:
    print("Child")
```

```
SyntaxError: expected ':'
```

**Uneven indentation.** Every line in a block must line up exactly, with the
same number of spaces:

```python
age = 15
if age >= 13:
    print("Teenager")
  print("Welcome")
```

```
IndentationError: unindent does not match any outer indentation level
```

## Check your understanding

Work out the answer in your head (or on paper) **before** you open it. Then
run the code to check.

**1.** What does this print?

```python
x = 10
if x > 5:
    print("A")
elif x > 8:
    print("B")
else:
    print("C")
```

<details>
<summary>Answer</summary>

```
A
```

`10 > 8` is also true, but it doesn't matter: once the first branch has run,
the rest of the chain is skipped.

</details>

**2.** Now the `elif` is a separate `if`. What does this print?

```python
x = 10
if x > 5:
    print("A")
if x > 8:
    print("B")
```

<details>
<summary>Answer</summary>

```
A
B
```

These are two separate decisions, so both are checked, and both are true.

</details>

**3.** What does this print?

```python
word = "Python"
if word == "python":
    print("same")
else:
    print("different")
```

<details>
<summary>Answer</summary>

```
different
```

`==` is exact, and `"P"` is not the same as `"p"`. Use
`word.lower() == "python"` to ignore capitals.

</details>

**4.** For which whole numbers does this print `medium`?

```python
n = 7
if n < 5:
    print("small")
elif n < 10:
    print("medium")
else:
    print("large")
```

<details>
<summary>Answer</summary>

```
medium
```

It prints `medium` for **5, 6, 7, 8 and 9**. Anything below 5 is caught by the
first branch, so the `elif` only ever sees numbers that are 5 or more.

</details>

## Summary

- `if condition:` runs its indented block only when the condition is `True`.
- `else:` runs when the `if` (and any `elif`s) didn't. It never has a condition.
- `elif condition:` adds more choices. Python runs the **first** true branch
  and skips the rest, so order matters.
- Separate `if`s are separate decisions: each one is checked.
- Blocks are marked by indentation (4 spaces), and every `if` / `elif` /
  `else` line ends with a colon.
- Strings compare exactly, so clean user input with `.strip().lower()` first.
- Test your decisions at the boundaries, not just in the middle.

## Practice

### ✏️ Mini practices

Open `exercises.py`. Like Unit 1, you replace each `None` with your answer, but
most answers now need an `if` statement. Delete the `= None` line and write an
`if` that sets the variable in each branch.

### 🏋️ Larger practice: Grade calculator

Open `practice.py` and write a program that turns a test score into a grade.

**Requirements**

- [ ] Ask for the score with `input()`. It is a whole number from 0 to 100.
- [ ] Print `Grade:` followed by the letter grade:

  | Score | Grade |
  |-------|-------|
  | 90 to 100 | `A` |
  | 80 to 89 | `B` |
  | 70 to 79 | `C` |
  | 60 to 69 | `D` |
  | below 60 | `F` |

- [ ] Then print `You passed.` if the score is 60 or more, or
  `You did not pass.` if it's less than 60.
- [ ] If the score is exactly 100, also print `Perfect score!` at the end.

**Example run** (the user typed `85`)

```
Score: 85
Grade: B
You passed.
```

**Another example** (the user typed `100`)

```
Score: 100
Grade: A
You passed.
Perfect score!
```

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
