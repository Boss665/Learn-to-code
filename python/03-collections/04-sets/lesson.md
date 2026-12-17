# Unit 3, Lesson 04: Sets

A **set** is a collection where every item is **unique**: no duplicates
allowed. Sets are great for questions like *which different words are in this
text?* or *which friends do we have in common?*

## Making a set

Use curly brackets, like a dictionary but with no colons:

```python
colours = {"red", "green", "blue"}
print(len(colours))    # 3
```

If you add a duplicate, the set just ignores it:

```python
pets = {"cat", "dog", "cat", "cat"}
print(len(pets))       # 2
```

The easiest way to remove duplicates from a list is to turn it into a set:

```python
numbers = [3, 1, 3, 2, 1, 3]
unique = set(numbers)
print(unique)          # {1, 2, 3}
print(len(unique))     # 3

print(set("hello"))    # the letters h, e, l and o (each just once)
```

### The empty set

Careful! `{}` makes an empty **dictionary**, not an empty set. For an empty
set, use `set()`:

```python
nothing = {}
print(type(nothing))   # <class 'dict'>

empty = set()
print(type(empty))     # <class 'set'>
```

## Sets have no order

A set doesn't keep its items in any particular order, so it has no indexes:

```python
colours = {"red", "green", "blue"}
print(colours[0])   # TypeError: 'set' object is not subscriptable
```

When you print a set of strings, the order can even be different each time you
run the program! When the order matters, use `sorted()`, which gives you back a
**list**:

```python
colours = {"red", "green", "blue"}
print(sorted(colours))              # ['blue', 'green', 'red']
print(", ".join(sorted(colours)))   # blue, green, red
```

You can still loop over a set with `for`. You just can't rely on the order.

## Adding and removing

| Code | What it does |
|------|--------------|
| `items.add(x)` | adds `x` (does nothing if it's already there) |
| `items.remove(x)` | removes `x` (error if it isn't there) |
| `items.discard(x)` | removes `x` if it's there (no error if it isn't) |

```python
tags = {"python", "code"}
tags.add("fun")
tags.add("python")       # already there, so nothing changes
tags.discard("code")
print(sorted(tags))      # ['fun', 'python']
```

## Fast membership checks

`in` works on sets, and it's **very** fast, even for huge sets. A list has to
check its items one by one; a set can jump straight to the answer.
A common pattern is keeping track of what you've already seen:

```python
seen = set()
for word in ["hi", "bye", "hi", "ok", "bye"]:
    if word in seen:
        print(f"Already seen: {word}")
    else:
        seen.add(word)
```

```
Already seen: hi
Already seen: bye
```

## Set maths

Sets can be combined like the circles in a Venn diagram:

```python
a = {"Ana", "Ben", "Cy"}
b = {"Cy", "Dee", "Ana"}
```

| Operation | Symbol | Method | Gives you | Result |
|-----------|--------|--------|-----------|--------|
| union | `a \| b` | `a.union(b)` | everything in either set | `{'Ana', 'Ben', 'Cy', 'Dee'}` |
| intersection | `a & b` | `a.intersection(b)` | only what's in **both** | `{'Ana', 'Cy'}` |
| difference | `a - b` | `a.difference(b)` | in `a` but **not** in `b` | `{'Ben'}` |
| symmetric difference | `a ^ b` | `a.symmetric_difference(b)` | in one or the other, **not both** | `{'Ben', 'Dee'}` |

(Remember, the order the items print in may differ.)

```python
print(sorted(a & b))    # ['Ana', 'Cy']
print(sorted(a - b))    # ['Ben']
print(sorted(b - a))    # ['Dee']   (order matters for difference!)
```

## What can go in a set?

Sets can hold numbers, strings and tuples, but **not** lists or dictionaries
(because those can change):

```python
ok = {(1, 2), (3, 4)}     # fine: tuples can't change
bad = {[1, 2], [3, 4]}    # TypeError: lists are "unhashable"
```

## Which collection should I use?

You've now met all four of Python's main collections:

| Collection | Looks like | Ordered? | Can change? | Duplicates? | Use it for |
|------------|-----------|----------|-------------|-------------|------------|
| list | `[1, 2, 3]` | yes | yes | yes | a sequence of things you'll add to or change |
| tuple | `(1, 2, 3)` | yes | no | yes | a few values that belong together |
| dictionary | `{"a": 1}` | yes | yes | keys: no | looking things up by a key |
| set | `{1, 2, 3}` | no | yes | no | unique items and fast `in` checks |

## Why is `in` so fast on a set?

Imagine looking for a word in a book. You could read every page until you find
it (that's what `in` does with a list), or you could use the **index** at the
back, which tells you exactly which page to turn to (that's what a set does).

When you add an item to a set, Python uses the item's value to work out a
"page number" for it, called its **hash**. Later, to check whether something is
in the set, Python works out the same page number and looks only there.

That's also why sets can't hold lists: if a list changed after being added, its
page number would change too, and Python would look in the wrong place.
Dictionaries find their keys in exactly the same way, which is why dictionary
keys can't be lists either.

## `set("hello")` is not `{"hello"}`

These look similar but do very different things:

```python
print(len(set("hello")))    # 4   (set() takes the string apart: h, e, l, o)
print(len({"hello"}))       # 1   (curly brackets: one item, the whole word)
```

`set(something)` goes through `something` item by item, like a `for` loop. For
a string, the items are its characters.

## Subsets: is everything in one set also in another?

`a <= b` asks *"is every item of `a` also in `b`?"* This is called being a
**subset**. You can also write `a.issubset(b)`.

```python
print({"x", "y"} <= {"x", "y", "z"})    # True
print({"x", "w"} <= {"x", "y", "z"})    # False   ("w" is missing)
```

## Worked example: can I bake this?

**The problem:** given a recipe's ingredients and what's in the cupboard, say
whether you can bake it, and if not, what you need to buy.

**Thinking it through:** we don't care about order or duplicates, only "is it
there or not", so sets are perfect. "Can I bake it?" means "is the recipe a
subset of the cupboard?". "What do I need?" means "what's in the recipe but not
in the cupboard?", which is a difference.

```python
recipe = {"flour", "eggs", "milk", "sugar"}
cupboard = {"flour", "milk", "salt", "eggs", "butter"}

if recipe <= cupboard:
    print("You can bake it!")
else:
    missing = recipe - cupboard
    print(f"You need to buy: {', '.join(sorted(missing))}")
```

```
You need to buy: sugar
```

Two lines of set maths replaced what would have been two loops with lists.
And because we used `sorted`, the output is the same every time, even though
sets have no order.

## Common mistakes

**Using `{}` for an empty set.** It makes an empty dictionary. Use `set()`.

**Removing something that isn't there.** `remove` raises an error; `discard`
doesn't:

```python
letters = {"a", "b"}
letters.remove("z")
```

```
KeyError: 'z'
```

**Expecting an order.** Sets have no index (`colours[0]` is a `TypeError`),
and the order they print in can change. Use `sorted()` when order matters.

**Getting a difference the wrong way round.** `a - b` and `b - a` are
different. Say it in words to check: `recipe - cupboard` is *"in the recipe,
but not in the cupboard"*.

**Adding a list to a set.** `add` adds **one** item, and a list can't be a set
item. To add several items at once, use `update`, which adds each one:

```python
tags = {"python"}
tags.update(["fun", "code"])
print(sorted(tags))    # ['code', 'fun', 'python']
```

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
print(len({1, 2, 2, 3, 3, 3}))
```

<details>
<summary>Answer</summary>

```
3
```

The duplicates are dropped, leaving 1, 2 and 3.

</details>

**2.** What does this print?

```python
a = {1, 2, 3}
b = {3, 4}
print(sorted(a | b))
print(sorted(a & b))
print(sorted(b - a))
```

<details>
<summary>Answer</summary>

```
[1, 2, 3, 4]
[3]
[4]
```

</details>

**3.** What does this print?

```python
seen = set()
for word in ["red", "blue", "red", "red", "green"]:
    seen.add(word)
print(len(seen))
```

<details>
<summary>Answer</summary>

```
3
```

Adding `"red"` again does nothing, because it's already there.

</details>

**4.** Which collection would you use for each of these: a list, a tuple, a
dictionary or a set?

1. Guests' names, in the order they arrived
2. A birthday, as day, month and year
3. The price of each item in a shop
4. The different countries your website's visitors came from

<details>
<summary>Answer</summary>

1. A **list**: the order matters, and it grows as guests arrive.
2. A **tuple**: always three values that belong together, like `(10, 12, 1815)`.
3. A **dictionary**: you look up a price by the item's name.
4. A **set**: you only care which countries, not how many times each appears.

</details>

## Summary

- A set holds **unique** items, with no order: `{"a", "b"}`.
- `set(items)` removes duplicates. An empty set is `set()`, **not** `{}`.
- `.add(x)` adds one item; `.update(items)` adds several; `.discard(x)` removes
  safely; `.remove(x)` raises an error if `x` is missing.
- `in` is very fast on a set, even a huge one.
- Sets have no indexes. Use `sorted()` when you need them in order.
- Set maths: `a | b` (either), `a & b` (both), `a - b` (in `a` only),
  `a ^ b` (in one but not both), `a <= b` (is every item of `a` in `b`?).
- Sets can hold numbers, strings and tuples, but not lists.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. One practice
asks you to change a set instead: write your code under the comment.

### 🏋️ Larger practice: Shared hobbies

Open `practice.py` and write a program that compares two people's hobbies.

**Requirements**

- [ ] Ask for your hobbies, then your friend's hobbies, with two `input()`s.
  Each answer is a list of hobbies separated by commas, like
  `chess, Hiking, reading`.
- [ ] Turn each answer into a **set** of hobbies. Clean each hobby: remove
  spaces from both ends and make it lower case. Ignore any empty hobbies (for
  example, from a comma at the end).
- [ ] Print these four lines, in this order. Each one lists hobbies in
  **alphabetical order**, separated by `, `:
  - `In common:` the hobbies you both have
  - `Only you:` the hobbies only you have
  - `Only your friend:` the hobbies only your friend has
  - `All hobbies:` every hobby either of you has
- [ ] If a line has no hobbies, print `none` instead, like `In common: none`.

**Example run** (the user typed `chess, Hiking, reading` and
`swimming,hiking,  CHESS,`)

```
Your hobbies: chess, Hiking, reading
Your friend's hobbies: swimming,hiking,  CHESS,
In common: chess, hiking
Only you: reading
Only your friend: swimming
All hobbies: chess, hiking, reading, swimming
```

> **Hint:** `", ".join(sorted(some_set))` gives you a sorted, comma-separated
> string. Check whether a set is empty with `if some_set:`: an empty set
> counts as `False`, just like an empty string.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
