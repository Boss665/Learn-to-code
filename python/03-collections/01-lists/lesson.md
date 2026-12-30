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
can slice them. It helps to picture a list as a row of numbered boxes:

```
              0         1          2
         ┌─────────┬──────────┬──────────┐
fruits → │ "apple" │ "banana" │ "cherry" │
         └─────────┴──────────┴──────────┘
             -3         -2         -1
```

The numbers on top count from the start; the ones underneath count from the
end. A list with 3 items has indexes 0, 1 and 2, so the last index is always
**one less** than the length.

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

## Does it change the list, or give you something back?

This trips up everyone at first. Some list tools **change the list itself** and
give back nothing (`None`). Others **leave the list alone** and give you back
a new value:

| Changes the list (gives back `None`) | Gives you something back |
|--------------------------------------|--------------------------|
| `items.append(x)` | `items.pop()` (the item it removed) |
| `items.insert(i, x)` | `sorted(items)` (a new sorted list) |
| `items.remove(x)` | `items.copy()` (a new copy) |
| `items.sort()` | `len(items)`, `sum(items)`, `max(items)`, `min(items)` |
| `items.reverse()` | `items.count(x)`, `items.index(x)` |

So **never** store the result of a method from the left-hand column. This
throws your list away:

```python
numbers = [3, 1, 2]
numbers = numbers.sort()    # BUG: sort() gives back None
print(numbers)              # None
```

Either sort in place, `numbers.sort()`, or make a new sorted list,
`numbers = sorted(numbers)`.

## Worked example: a top-3 high-score table

**The problem:** a game keeps its 3 best scores. When a new score comes in,
update the table, then print it.

**Thinking it through:** add the new score, put the scores in order (biggest
first), then keep only the first three.

```python
high_scores = [450, 1200, 800]
new_score = 950

high_scores.append(new_score)       # [450, 1200, 800, 950]
high_scores.sort(reverse=True)      # [1200, 950, 800, 450]
high_scores = high_scores[:3]       # [1200, 950, 800]

for place, score in enumerate(high_scores, start=1):
    print(f"{place}. {score}")
```

```
1. 1200
2. 950
3. 800
```

Notice the last step: a slice gives back a **new** list, so we store it with
`high_scores = ...`. (That's the opposite of `sort()`, which changes the list
and gives back nothing!)

Would it still work if the new score were too low to make the table, say 100?
Yes: it would be sorted to the end, and the slice would cut it off.

## Common mistakes

**Going one past the end.** The last index is `len(items) - 1`, not
`len(items)`:

```python
items = ["a", "b", "c"]
print(items[len(items)])
```

```
IndexError: list index out of range
```

Use `items[-1]` (or `items[len(items) - 1]`) for the last item.

**Removing something that isn't there.**

```python
items = ["a", "b", "c"]
items.remove("z")
```

```
ValueError: list.remove(x): x not in list
```

Check first with `if "z" in items:`.

**Joining numbers.** `join` only works on a list of **strings**:

```python
numbers = [1, 2, 3]
print(", ".join(numbers))
```

```
TypeError: sequence item 0: expected str instance, int found
```

Build a list of strings first:

```python
numbers = [1, 2, 3]
texts = []
for number in numbers:
    texts.append(str(number))
print(", ".join(texts))    # 1, 2, 3
```

**Changing a list while looping over it.** Removing items from a list while
a `for` loop is going through it makes the loop skip items:

```python
numbers = [1, 2, 2, 3]
for number in numbers:
    if number == 2:
        numbers.remove(number)
print(numbers)    # [1, 2, 3]   (one 2 was missed!)
```

When the first `2` is removed, everything after it shifts one place left, so
the loop jumps straight past the second `2`. The safe way is to build a **new**
list of the items you want to keep:

```python
numbers = [1, 2, 2, 3]
kept = []
for number in numbers:
    if number != 2:
        kept.append(number)
print(kept)    # [1, 3]
```

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
letters = ["a", "b", "c", "d"]
print(letters[1:3])
print(letters[-2])
```

<details>
<summary>Answer</summary>

```
['b', 'c']
c
```

A slice stops **before** its end index, so `[1:3]` is items 1 and 2.

</details>

**2.** What does this print?

```python
a = [3, 1, 2]
b = sorted(a)
a.append(0)
print(a)
print(b)
```

<details>
<summary>Answer</summary>

```
[3, 1, 2, 0]
[1, 2, 3]
```

`sorted` made a separate new list, so adding to `a` afterwards doesn't affect
`b`.

</details>

**3.** What does this print?

```python
x = [1, 2]
y = x
y.append(3)
print(len(x))
```

<details>
<summary>Answer</summary>

```
3
```

`y = x` doesn't copy the list: `x` and `y` are two names for the **same** list.

</details>

**4.** What does this print?

```python
queue = ["Ana", "Ben", "Cy"]
served = queue.pop(0)
queue.append("Dee")
print(served)
print(queue)
```

<details>
<summary>Answer</summary>

```
Ana
['Ben', 'Cy', 'Dee']
```

</details>

## Summary

- A list holds many values in order: `items = ["a", "b", "c"]`.
- Indexes start at 0; `-1` is the last item. Slices like `items[1:3]` stop
  before the end index.
- Lists can change: `items[0] = ...`, `.append()`, `.insert()`, `.remove()`,
  `.pop()`.
- `sorted(items)` gives a new sorted list; `items.sort()` sorts in place and
  gives back `None`.
- `sum`, `min`, `max` and `len` work on lists of numbers.
- Loop with `for item in items:`, or with `enumerate(items, start=1)` to number
  them.
- `text.split()` turns a string into a list; `", ".join(items)` turns a list
  of strings back into one string.
- `b = a` gives one list two names; use `a.copy()` for a real copy.
- Don't remove items from a list while looping over it: build a new list
  instead.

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
