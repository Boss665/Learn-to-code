# Unit 2, Lesson 03: `while` Loops

Computers are great at doing the same thing over and over without getting
bored. A **loop** runs a block of code many times. In this lesson you'll learn
the `while` loop: it keeps going **while** a condition is true.

## Your first loop

```python
count = 1

while count <= 5:
    print(count)
    count = count + 1

print("Done!")
```

```
1
2
3
4
5
Done!
```

A `while` looks a lot like an `if`: a condition, a colon, and an indented block.
The difference is what happens at the end of the block. An `if` moves on.
A `while` **goes back up and checks the condition again**. Each trip through
the block is called an **iteration**.

Here's what happens, step by step:

| `count` | `count <= 5`? | What happens |
|---------|---------------|--------------|
| 1 | `True` | print 1, `count` becomes 2 |
| 2 | `True` | print 2, `count` becomes 3 |
| … | … | … |
| 5 | `True` | print 5, `count` becomes 6 |
| 6 | `False` | stop looping, print `Done!` |

## Shortcut: `+=` and friends

Changing a variable based on its old value is so common that Python has a
shortcut for it:

| Shortcut | Means |
|----------|-------|
| `x += 1` | `x = x + 1` |
| `x -= 2` | `x = x - 2` |
| `x *= 3` | `x = x * 3` |
| `x /= 4` | `x = x / 4` |

`+=` works on strings too: `text += "!"` adds `!` to the end of `text`.

## Infinite loops

If the condition never becomes `False`, the loop never stops:

```python
count = 1
while count <= 5:
    print(count)      # forgot count += 1, so count is always 1!
```

This prints `1` forever. If it happens to you, press **Ctrl+C** in the
terminal to stop the program. Then check that something inside your loop
moves it towards the end.

## Adding things up

A very common pattern: start a **total** at 0 and add to it each time round.

```python
total = 0
number = 1

while number <= 4:
    total += number
    number += 1

print(total)   # 10   (1 + 2 + 3 + 4)
```

The same idea works for building up a string:

```python
stars = ""
while len(stars) < 5:
    stars += "*"
print(stars)   # *****
```

## Looping until the user is done

`while` is perfect when you don't know in advance how many times to loop,
for example when it depends on what the user types:

```python
password = input("Password: ")

while password != "swordfish":
    print("Wrong, try again.")
    password = input("Password: ")

print("Welcome in!")
```

The loop keeps asking until the user gets it right, whether that takes 1 try
or 100.

## `break`: leave the loop right now

`break` jumps straight out of the loop, skipping the rest of the block.
It's often used with `while True:`, a loop that would run forever if nothing
stopped it:

```python
while True:
    word = input("Say something (or 'quit'): ")
    if word == "quit":
        break
    print(f"You said: {word}")

print("Bye!")
```

This reads well: *keep going forever... unless the user types `quit`.*

## `continue`: skip to the next iteration

`continue` jumps back to the top of the loop, skipping the rest of the block
**this time round only**:

```python
number = 0

while number < 10:
    number += 1
    if number % 3 == 0:
        continue          # skip multiples of 3
    print(number, end=" ")
```

```
1 2 4 5 7 8 10
```

(`print(..., end=" ")` ends with a space instead of a new line, so everything
prints on one line.)

Be careful with `continue` in a `while` loop. Here, `number += 1` comes
**before** the `continue`. If it came after, `continue` would skip it whenever
`number` was a multiple of 3, so `number` would stop changing and the loop
would run forever.

## Counting

Another common pattern is counting how many times something happened:

```python
guesses = 0
secret = "blue"
guess = ""

while guess != secret:
    guess = input("Guess my favourite colour: ").strip().lower()
    guesses += 1

print(f"You got it in {guesses} guesses!")
```

## The three parts of every loop

Almost every `while` loop has the same three parts. If your loop misbehaves,
check each one:

```python
count = 1            # 1. START: set up the variable the condition uses
while count <= 3:    # 2. CONDITION: checked before every trip round the loop
    print(count)
    count += 1       # 3. STEP: move one step closer to the end
```

```
1
2
3
```

| If this part is wrong... | ...this happens |
|--------------------------|-----------------|
| **Start** is missing | `NameError`: the condition uses a variable that doesn't exist yet |
| **Start** is wrong | the loop begins in the wrong place, or never runs at all |
| **Condition** is wrong | the loop runs one time too many, one too few, or forever |
| **Step** is missing | the condition never changes: an infinite loop |

## Tracing a loop by hand

When a loop confuses you, **trace** it: make a table with a column for each
variable, and fill in a row each time round the loop.

```python
total = 0
number = 2

while number <= 8:
    total += number
    number += 2

print(total)
```

```
20
```

| | `number <= 8`? | `total` | `number` |
|---|---|---|---|
| before the loop | | 0 | 2 |
| after trip 1 | `2 <= 8` ✔ | 2 | 4 |
| after trip 2 | `4 <= 8` ✔ | 6 | 6 |
| after trip 3 | `6 <= 8` ✔ | 12 | 8 |
| after trip 4 | `8 <= 8` ✔ | 20 | 10 |
| | `10 <= 8` ✘ stop | | |

So the loop adds 2 + 4 + 6 + 8 and prints `20`.

You can also let Python do the tracing: add a temporary `print` inside the loop,
like `print("total:", total, "number:", number)`, and delete it once you've
found the problem.

## Off-by-one errors

The most common loop bug is running one time too many or too few. It usually
comes down to `<` versus `<=`:

```python
count = 1
while count < 5:
    print(count, end=" ")
    count += 1
```

```
1 2 3 4
```

That's only 4 numbers, because when `count` is 5, `5 < 5` is `False`. If you
wanted 1 to 5, use `count <= 5`. Whenever you write a loop, check the **first**
and **last** time round: *what's the first value? What's the last value? Is that
what I wanted?*

## Worked example: asking until the answer is valid

**The problem:** ask the user for a number from 1 to 10, and keep asking until
they give one.

**Thinking it through:** we don't know how many tries it will take, so this is
a `while` loop. The loop should keep going **while the answer is bad**, which
means less than 1 **or** more than 10.

```python
number = int(input("Pick a number from 1 to 10: "))

while number < 1 or number > 10:
    print("That's not from 1 to 10.")
    number = int(input("Pick a number from 1 to 10: "))

print(f"You picked {number}.")
```

```
Pick a number from 1 to 10: 15
That's not from 1 to 10.
Pick a number from 1 to 10: 0
That's not from 1 to 10.
Pick a number from 1 to 10: 7
You picked 7.
```

Notice that `input` appears **twice**: once before the loop, so the condition has
something to check the first time, and once at the end of the loop, to get a new
answer (that's the loop's *step*). If the user types a good number straight
away, the loop body never runs at all.

The same program with `while True` and `break` only needs one `input`:

```python
while True:
    number = int(input("Pick a number from 1 to 10: "))
    if 1 <= number <= 10:
        break
    print("That's not from 1 to 10.")

print(f"You picked {number}.")
```

Both versions work. Use whichever you find easier to read.

## Common mistakes

**Resetting the total inside the loop.** The start of a total belongs
**before** the loop. Inside the loop, it goes back to 0 every time round:

```python
number = 1
while number <= 3:
    total = 0          # BUG: this should be before the loop
    total += number
    number += 1

print(total)   # 3   (not 6!)
```

**Forgetting to ask again.** If the user's answer is only read once, before the
loop, a wrong answer can never change, so this loop prints
`Wrong, try again.` forever:

```python
password = input("Password: ")

while password != "swordfish":
    print("Wrong, try again.")
    # BUG: missing  password = input("Password: ")  here
```

**Forgetting to indent the step.** Only the indented lines repeat. Here
`count -= 1` isn't indented, so it isn't part of the loop. The loop prints `5`
forever, and the last line never runs:

```python
count = 5
while count > 0:
    print(count)
count -= 1
```

**Writing `while` when you mean `if`.** `while` repeats; `if` checks once.
`while age >= 18: print("Adult")` would print `Adult` forever, because nothing
in the loop changes `age`.

Remember: if your program gets stuck, press **Ctrl+C** to stop it.

## Check your understanding

Work out the answer before you open it. Tracing on paper helps!

**1.** What does this print?

```python
n = 10
while n > 0:
    n -= 3
print(n)
```

<details>
<summary>Answer</summary>

```
-2
```

`n` goes 10 → 7 → 4 → 1 → -2. When it's 1, `1 > 0` is still true, so it goes
round once more. Then `-2 > 0` is false and the loop stops.

</details>

**2.** How many times does this print `Hi`?

```python
count = 0
while count < 3:
    print("Hi")
    count += 1
```

<details>
<summary>Answer</summary>

```
Hi
Hi
Hi
```

Three times, for `count` = 0, 1 and 2. Starting at 0 and using `<` is a handy
way to loop an exact number of times.

</details>

**3.** What does this print?

```python
x = 1
while x < 100:
    x *= 3
print(x)
```

<details>
<summary>Answer</summary>

```
243
```

`x` goes 1 → 3 → 9 → 27 → 81 → 243. The loop checks `x < 100` **before** each
trip, so when `x` is 81 it goes round once more and becomes 243.

</details>

**4.** What does this print?

```python
total = 0
number = 0
while number < 6:
    number += 1
    if number % 2 == 0:
        continue
    total += number
print(total)
```

<details>
<summary>Answer</summary>

```
9
```

`continue` skips the even numbers, so only 1 + 3 + 5 are added.

</details>

## Summary

- A `while` loop repeats its block **while** its condition is `True`, checking
  the condition before every trip round.
- Every loop needs a **start**, a **condition** and a **step**. A missing step
  means an infinite loop (press **Ctrl+C** to stop it).
- `x += 1` is short for `x = x + 1`. There's also `-=`, `*=` and `/=`.
- Totals and counters start **before** the loop and change **inside** it.
- `while True:` with `break` keeps going until something inside the loop says
  stop.
- `continue` skips the rest of this trip round and goes back to the top.
- Use `while` when you don't know in advance how many times you'll loop.
- Check the first and last time round to avoid off-by-one errors.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. Each one needs a
`while` loop, so build the answer up with a loop instead of typing it in.

> **Careful:** if one of your loops never stops, `check.py` will seem to hang.
> Press **Ctrl+C**, then look for a loop that never reaches its end.

### 🏋️ Larger practice: Shopping total

Open `practice.py` and write a program that adds up prices at a till.

**Requirements**

- [ ] Keep asking for a price with `input()` until the user types `done`.
- [ ] `done` should work whatever capitals or spaces the user types
  (`DONE`, ` Done `...). You can assume that everything else they type is a number.
- [ ] Prices may have decimals, like `2.50`.
- [ ] If a price is **negative**, print `Prices can't be negative.` and don't
  count it.
- [ ] After `done`, print `Items:` followed by how many prices were counted.
- [ ] Then print `Total: $` followed by the total with exactly 2 decimal places,
  like `Total: $12.50`.
- [ ] If the total is 50 or more, print `You get free delivery!` at the end.

**Example run** (the user typed `20`, `-5`, `30.25` and `done`)

```
Price (or done): 20
Price (or done): -5
Prices can't be negative.
Price (or done): 30.25
Price (or done): done
Items: 2
Total: $50.25
You get free delivery!
```

> **Hint:** use `while True:` with `break` when the user types `done`, and
> `continue` for a negative price.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
