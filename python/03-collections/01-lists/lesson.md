# Unit 3, Lesson 01: Lists

So far each variable has held **one** value. But programs often deal with
many things at once: a class of students, a basket of shopping, a high-score
table. A **list** holds many values in a single variable, in order.

## Making a list

Put the items in square brackets, separated by commas:

```python
fruits = ["apple", "banana", "cherry"]
scores = [72, 90, 55]
mixed = ["Ada", 36, True]     # a list can hold different types
empty = []                    # a list with nothing in it (yet)

print(fruits)        # ['apple', 'banana', 'cherry']
print(len(fruits))   # 3
```

## Indexing and slicing

Lists work just like strings: each item has an index starting at 0, and you
can slice them.

```python
fruits = ["apple", "banana", "cherry", "date"]

print(fruits[0])      # apple
print(fruits[-1])     # date
print(fruits[1:3])    # ['banana', 'cherry']
print(fruits[:2])     # ['apple', 'banana']
```

Asking for an index that doesn't exist is an error:

```python
print(fruits[10])     # IndexError: list index out of range
```

## Lists can change

Here's the big difference from strings: you **can** change a list after
you've made it. Change one item by assigning to its index:

```python
fruits = ["apple", "banana", "cherry"]
fruits[1] = "blueberry"
print(fruits)    # ['apple', 'blueberry', 'cherry']
```

## Adding and removing items

| Code | What it does |
|------|--------------|
| `items.append(x)` | adds `x` to the end |
| `items.insert(i, x)` | adds `x` at index `i`, moving the rest along |
| `items.remove(x)` | removes the first item equal to `x` (error if it isn't there) |
| `items.pop()` | removes the last item and gives it back |
| `items.pop(i)` | removes the item at index `i` and gives it back |

```python
queue = ["Ana", "Ben"]
queue.append("Cy")        # ['Ana', 'Ben', 'Cy']
queue.insert(0, "Dee")    # ['Dee', 'Ana', 'Ben', 'Cy']
queue.remove("Ben")       # ['Dee', 'Ana', 'Cy']
first = queue.pop(0)      # first is 'Dee'; queue is ['Ana', 'Cy']
print(first, queue)       # Dee ['Ana', 'Cy']
```

Notice these methods change the list **in place**. You write
`queue.append("Cy")`, not `queue = queue.append("Cy")`. (`append` gives back
`None`, so that would replace your list with `None`!)

## Is it in the list?

`in` works on lists too:

```python
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)      # True
print("kiwi" in fruits)        # False
print("kiwi" not in fruits)    # True
```

Check before you `remove`, to avoid an error:

```python
if "kiwi" in fruits:
    fruits.remove("kiwi")
```

## Sorting

There are two ways to sort, and the difference matters:

```python
numbers = [8, 3, 12, 5]

in_order = sorted(numbers)    # gives back a NEW sorted list
print(in_order)               # [3, 5, 8, 12]
print(numbers)                # [8, 3, 12, 5]   (unchanged)

numbers.sort()                # sorts THIS list, in place
print(numbers)                # [3, 5, 8, 12]
```

Add `reverse=True` to sort biggest first: `sorted(numbers, reverse=True)`.
Strings sort alphabetically, but all capital letters come before all lower-case
ones, so `"Zoe"` comes before `"adam"`.

## Handy functions for numbers

```python
scores = [72, 90, 55]
print(sum(scores))    # 217
print(max(scores))    # 90
print(min(scores))    # 55
print(sum(scores) / len(scores))    # 72.33333333333333  (the average)
```

## Looping over a list

A `for` loop visits each item in turn, just like the letters of a string:

```python
for fruit in ["apple", "banana", "cherry"]:
    print(f"I like {fruit}s")
```

```
I like apples
I like bananas
I like cherrys
```

(Python doesn't know English spelling!)

If you also want a number for each item, use `enumerate`. It gives you the
number **and** the item each time round. `start=1` makes it count from 1:

```python
for number, fruit in enumerate(["apple", "banana", "cherry"], start=1):
    print(f"{number}. {fruit}")
```

```
1. apple
2. banana
3. cherry
```

## Building a list with a loop

Start with an empty list and `append` to it:

```python
squares = []
for number in range(1, 6):
    squares.append(number * number)
print(squares)    # [1, 4, 9, 16, 25]
```

This works with `input()` too:

```python
names = []
for number in range(3):
    names.append(input("Name: "))
print(names)
```

## Strings to lists and back

`split` breaks a string into a list. With no argument it splits on spaces:

```python
words = "the quick brown fox".split()
print(words)               # ['the', 'quick', 'brown', 'fox']

parts = "red,green,blue".split(",")
print(parts)               # ['red', 'green', 'blue']
```

`join` does the opposite. You call it **on the separator** and give it a list
of strings:

```python
print(" ".join(words))     # the quick brown fox
print(", ".join(parts))    # red, green, blue
print("-".join(words))     # the-quick-brown-fox
```

## Careful: two names for one list

Assigning a list to another variable doesn't copy it. Both names point to the
**same** list:

```python
a = [1, 2, 3]
b = a
b.append(4)
print(a)    # [1, 2, 3, 4]   (a changed too!)
```

To make a separate copy, use `.copy()`:

```python
a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a)    # [1, 2, 3]
print(b)    # [1, 2, 3, 4]
```

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. A few practices
ask you to change a list instead: write your code under the comment.

### 🏋️ Larger practice: Class scores

Open `practice.py` and write a program that collects test scores and reports
on them.

**Requirements**

- [ ] Ask `How many scores?` with `input()`. It will be a whole number, at
  least 1.
- [ ] Then ask for that many scores, one at a time, numbered from 1, like
  `Score 1: `, `Score 2: `... Each score is a whole number. Store them in a
  **list**.
- [ ] Print `Highest:` followed by the highest score.
- [ ] Print `Lowest:` followed by the lowest score.
- [ ] Print `Average:` followed by the average, with exactly 2 decimal places.
- [ ] Print `Above average:` followed by **how many** scores are above the
  average.
- [ ] Print `Sorted:` followed by the list of scores sorted from lowest to
  highest, like `Sorted: [55, 72, 90]`. (Printing a list shows the brackets;
  that's fine here.)

**Example run** (the user typed `3`, `72`, `90` and `55`)

```
How many scores? 3
Score 1: 72
Score 2: 90
Score 3: 55
Highest: 90
Lowest: 55
Average: 72.33
Above average: 1
Sorted: [55, 72, 90]
```

> **Why a list?** To count the scores above the average, you need the average
> first, and you can only work that out once you have all the scores. So you
> have to keep every score until the end.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
