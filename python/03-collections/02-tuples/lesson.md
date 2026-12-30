# Unit 3, Lesson 02: Tuples

A **tuple** is like a list that can't be changed. That sounds like a
limitation, but it's useful: a tuple is a good way to keep a few values that
belong together, like the parts of a date or a point on a map.

## Making a tuple

Use round brackets instead of square ones:

```python
point = (3, 7)
birthday = (10, "December", 1815)
colours = ("red", "green", "blue")

print(point)         # (3, 7)
print(len(colours))  # 3
```

The brackets are actually optional. It's the **commas** that make a tuple:

```python
point = 3, 7
print(point)         # (3, 7)
```

### The one-item tuple

Because brackets are also used in maths, `(5)` is just the number 5.
To make a tuple with one item, add a comma:

```python
not_a_tuple = (5)
one_item = (5,)
print(type(not_a_tuple))   # <class 'int'>
print(type(one_item))      # <class 'tuple'>
```

## Reading a tuple

Indexing, slicing, `len`, `in` and `for` loops all work just like lists:

```python
colours = ("red", "green", "blue")
print(colours[0])          # red
print(colours[-1])         # blue
print(colours[:2])         # ('red', 'green')
print("green" in colours)  # True

for colour in colours:
    print(colour)
```

Tuples have two methods: `.count(x)` (how many times `x` appears) and
`.index(x)` (the index where `x` first appears).

## Tuples can't change

This is what makes a tuple different from a list:

```python
point = (3, 7)
point[0] = 10    # TypeError: 'tuple' object does not support item assignment
```

There's no `append`, `remove` or `sort` either. If you need a changed version,
make a new tuple:

```python
point = (3, 7)
point = (10, point[1])
print(point)     # (10, 7)
```

## Unpacking

You can pull a tuple apart into separate variables in one line. This is called
**unpacking**:

```python
person = ("Ada", 36, "London")
name, age, city = person

print(name)   # Ada
print(age)    # 36
print(city)   # London
```

You need exactly one variable for each item, or you'll get a `ValueError`.

### Swapping two variables

Unpacking gives a neat trick for swapping two values:

```python
a = 1
b = 2
a, b = b, a
print(a, b)   # 2 1
```

The right-hand side `b, a` makes the tuple `(2, 1)` first, then it is unpacked
into `a` and `b`.

## Lists of tuples

A list of tuples is a simple way to store a table of data, where each tuple is
one row:

```python
prices = [("apple", 2), ("bread", 3), ("milk", 4)]

for item, price in prices:
    print(f"{item}: ${price}")
```

```
apple: $2
bread: $3
milk: $4
```

The `for item, price in prices` line unpacks each tuple as it goes. This is
exactly what you were doing with `enumerate` in the last lesson: `enumerate`
gives back a tuple of `(number, item)` each time round.

## Sorting tuples

When Python compares two tuples, it compares the **first** items. Only if
those are equal does it look at the second items, and so on:

```python
print((1, "z") < (2, "a"))   # True   (1 is less than 2)
print((1, "a") < (1, "b"))   # True   (first items tie, "a" < "b")
```

So sorting a list of tuples sorts by the first item:

```python
results = [(58, "Ben"), (52, "Ana"), (61, "Cy")]
print(sorted(results))   # [(52, 'Ana'), (58, 'Ben'), (61, 'Cy')]
```

That means you can choose what to sort by just by putting it first.

## Converting

`tuple()` and `list()` convert between the two:

```python
print(tuple([1, 2, 3]))   # (1, 2, 3)
print(list((1, 2, 3)))    # [1, 2, 3]
```

## List or tuple?

| Use a **list** when... | Use a **tuple** when... |
|------------------------|-------------------------|
| you'll add, remove or change items | the values shouldn't change |
| every item is the same kind of thing (a list of names) | each position means something different (name, age, city) |
| you don't know how many items there will be | there's always the same number of items |

## Why have tuples at all?

If a list can do everything a tuple can, and more, why bother with tuples?

1. **Safety.** Some data should never change, like the days of the week or the
   size of a game board. A tuple can't be changed by accident, by you or by
   anyone else's code.
2. **Meaning.** A tuple says "these few values belong together, and each
   position means something": `(x, y)`, `(name, age, city)`. A list says
   "here's a collection of similar things, and there might be more later".
3. **Some places need values that can't change.** In the next two lessons
   you'll see that a tuple can be a dictionary key or go in a set, but a list
   can't.
4. **Functions use them.** In Unit 4 you'll see tuples used to hand back more
   than one value from a function.

## Worked example: following a treasure map

**The problem:** you start at position `(0, 0)` on a grid. A treasure map gives
a list of moves, each one `(steps right, steps up)`. Where do you end up?

**Thinking it through:** each move is a pair of numbers that belong together,
so it's a tuple, and the map is a list of them. Our position is also a tuple.
We can't change a tuple, so after each move we build a **new** position tuple.

```python
position = (0, 0)
moves = [(2, 0), (0, 3), (-1, 1)]

for right, up in moves:
    x, y = position
    position = (x + right, y + up)
    print(f"Moved ({right}, {up}), now at {position}")

print(f"The treasure is at {position}!")
```

```
Moved (2, 0), now at (2, 0)
Moved (0, 3), now at (2, 3)
Moved (-1, 1), now at (1, 4)
The treasure is at (1, 4)!
```

Two kinds of unpacking are working together here:

- `for right, up in moves:` unpacks each move tuple as the loop goes.
- `x, y = position` unpacks the current position, so we can do maths on each
  part, and then we pack the answers into a new tuple.

## Common mistakes

**Forgetting the comma in a one-item tuple.** `(5)` is just the number 5. Write
`(5,)`.

**Unpacking into the wrong number of variables.** You need exactly one variable
per item:

```python
a, b = (1, 2, 3)
```

```
ValueError: too many values to unpack (expected 2)
```

```python
a, b, c = (1, 2)
```

```
ValueError: not enough values to unpack (expected 3, got 2)
```

**Trying to change a tuple.** Tuples have no `append`, `remove` or `sort`:

```python
point = (1, 2)
point.append(3)
```

```
AttributeError: 'tuple' object has no attribute 'append'
```

If you need to change it, either make a new tuple, or use a list instead.

**Putting things in the wrong order.** Tuples sort by their **first** item, so
the order you choose matters. These runners are stored as `(name, time)`:

```python
runners = [("Cy", 50), ("Ana", 61)]
print(sorted(runners))    # [('Ana', 61), ('Cy', 50)]
```

That's sorted by name, not by time! To sort by time, store the time first:
`(time, name)`.

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
t = (4, 5, 6)
print(t[1:])
print(len(t))
```

<details>
<summary>Answer</summary>

```
(5, 6)
3
```

A slice of a tuple is a tuple.

</details>

**2.** What does this print?

```python
point = (2, 9)
x, y = point
x = 100
print(point)
```

<details>
<summary>Answer</summary>

```
(2, 9)
```

Unpacking copies the values into new variables. Changing `x` afterwards doesn't
change the tuple (nothing can!).

</details>

**3.** Which of these are tuples: `(7)`, `(7,)`, `7,` and `[7]`?

<details>
<summary>Answer</summary>

`(7,)` and `7,` are tuples: it's the comma that matters. `(7)` is just the
number 7, and `[7]` is a list.

</details>

**4.** What does this print?

```python
pairs = [(3, "c"), (1, "z"), (3, "a")]
print(sorted(pairs))
```

<details>
<summary>Answer</summary>

```
[(1, 'z'), (3, 'a'), (3, 'c')]
```

Sorted by the first item. The two tuples starting with 3 are a tie, so Python
compares their second items: `"a"` comes before `"c"`.

</details>

## Summary

- A tuple is an ordered collection that **can't be changed**: `(3, 7)`.
- It's the comma that makes a tuple, so a one-item tuple is `(5,)`.
- Indexing, slicing, `len`, `in` and `for` all work like they do on lists.
- **Unpacking** pulls a tuple apart: `name, age = person`. You need exactly one
  variable per item.
- `a, b = b, a` swaps two variables.
- A list of tuples makes a simple table; `for a, b in pairs:` unpacks each row.
- Tuples compare and sort by their first item, then the second, and so on.
- Use a tuple for a fixed group of values that belong together; use a list
  for a collection that will grow or change.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. A few practices
ask you to write a line of code under the comment instead.

### 🏋️ Larger practice: Race results

Open `practice.py` and write a program that records the results of a race.

**Requirements**

- [ ] Ask `How many runners?` with `input()`. It will be a whole number, at
  least 1.
- [ ] For each runner, ask for their name and then their time in seconds,
  like `Runner 1 name: ` and `Runner 1 time: `. Times are whole numbers.
- [ ] Clean each name by removing spaces from both ends.
- [ ] Store each runner as a **tuple** of `(time, name)` in a list.
- [ ] Print `Results:`, then one line per runner, **fastest first**, numbered
  from 1, like `1. Ana (52s)`. If two runners have the same time, put them in
  alphabetical order. (Sorting your tuples does this for you!)
- [ ] Print `Winner:` followed by the fastest runner's name.
- [ ] Print `Gap:` followed by the difference in seconds between the fastest
  and the slowest time, like `Gap: 9s`.

**Example run** (the user typed `3`, `Ben`, `58`, `Ana`, `52`, `Cy` and `61`)

```
How many runners? 3
Runner 1 name: Ben
Runner 1 time: 58
Runner 2 name: Ana
Runner 2 time: 52
Runner 3 name: Cy
Runner 3 time: 61
Results:
1. Ana (52s)
2. Ben (58s)
3. Cy (61s)
Winner: Ana
Gap: 9s
```

> **Hint:** after sorting, the fastest runner is the first tuple and the
> slowest is the last. Unpack them: `best_time, best_name = results[0]`.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
