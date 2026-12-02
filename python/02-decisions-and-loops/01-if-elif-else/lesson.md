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
