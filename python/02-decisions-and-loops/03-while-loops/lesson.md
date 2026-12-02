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
