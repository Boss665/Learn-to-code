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
