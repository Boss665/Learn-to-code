# Unit 3, Lesson 03: Dictionaries

A list finds things by **position**: item 0, item 1, item 2... But often you
want to look something up by **name** instead: *what is Ana's phone number?
How many apples are in stock?* That's what a **dictionary** is for.

## Keys and values

A dictionary stores **pairs**. Each pair has a **key** (what you look up) and
a **value** (what you get back). Write it with curly brackets, with a colon
between each key and its value:

```python
ages = {"Ana": 12, "Ben": 14, "Cy": 11}

print(ages["Ben"])   # 14
print(len(ages))     # 3   (the number of pairs)
```

Just like a real dictionary: you look up a word (the key) to find its meaning
(the value). Or picture a two-column table, where you find a row by its key:

```
ages
┌───────┬───────┐
│  key  │ value │
├───────┼───────┤
│ "Ana" │  12   │
│ "Ben" │  14   │
│ "Cy"  │  11   │
└───────┴───────┘
```

With a list, you'd have to remember that Ben was item number 1. With a
dictionary, you just ask for `"Ben"`. Python finds it straight away, without
searching through the other entries, even if there are millions of them.

Keys are usually strings, but numbers and tuples work too. Values can be
anything: numbers, strings, lists, even other dictionaries.

## Looking up a key that isn't there

Asking for a key that doesn't exist is an error:

```python
print(ages["Dee"])   # KeyError: 'Dee'
```

There are two safe ways to handle this. Check first with `in`, which looks at
the **keys**:

```python
if "Dee" in ages:
    print(ages["Dee"])
else:
    print("I don't know Dee's age.")
```

Or use `.get()`, which gives back a default value instead of crashing:

```python
print(ages.get("Ben"))       # 14
print(ages.get("Dee"))       # None   (the default default!)
print(ages.get("Dee", 0))    # 0
```

## Adding, changing and removing

Assigning to a key adds a new pair, or replaces the value if the key is
already there:

```python
ages = {"Ana": 12}
ages["Ben"] = 14      # add:    {'Ana': 12, 'Ben': 14}
ages["Ana"] = 13      # change: {'Ana': 13, 'Ben': 14}
del ages["Ben"]       # remove: {'Ana': 13}
print(ages)           # {'Ana': 13}
```

Keys are **unique**: a dictionary can't have the same key twice. Values can
repeat, though.

`.pop(key)` removes a key and gives you back its value, like with lists.

## Looping over a dictionary

A `for` loop over a dictionary gives you the **keys**:

```python
ages = {"Ana": 12, "Ben": 14, "Cy": 11}

for name in ages:
    print(name, ages[name])
```

To get both the key and the value each time round, use `.items()`. It gives
you a tuple of `(key, value)`, which you can unpack:

```python
for name, age in ages.items():
    print(f"{name} is {age}")
```

```
Ana is 12
Ben is 14
Cy is 11
```

Use `.keys()` or `.values()` when you only want one side:

```python
print(sum(ages.values()))   # 37
print(max(ages.values()))   # 14
```

Dictionaries remember the order you added things in, so loops go through them
in that order.

## Counting with a dictionary

A dictionary is perfect for counting things. Here's the pattern:

```python
counts = {}
for letter in "banana":
    if letter in counts:
        counts[letter] += 1
    else:
        counts[letter] = 1
print(counts)   # {'b': 1, 'a': 3, 'n': 2}
```

The first time we see a letter we set its count to 1; after that we add 1.
With `.get()` you can write the same thing in one line:

```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
```

*Get the count so far (or 0 if this is the first time), add 1, and store it
back.*

## Finding the biggest value

To find the key with the biggest value, loop and remember the best so far:

```python
scores = {"Ana": 82, "Ben": 95, "Cy": 78}

best_name = ""
best_score = 0
for name, score in scores.items():
    if score > best_score:
        best_name = name
        best_score = score

print(best_name)   # Ben
```

Because the check is `>` (not `>=`), a later name with the **same** score
doesn't replace an earlier one, so ties go to whoever came first.

## Values can be lists

A value can be any type, including a list:

```python
classes = {
    "maths": ["Ana", "Ben"],
    "art": ["Cy"],
}
classes["art"].append("Dee")
print(classes["art"])    # ['Cy', 'Dee']
```

You can also have a **list of dictionaries**, where each dictionary describes
one thing:

```python
books = [
    {"title": "Dune", "pages": 412},
    {"title": "Matilda", "pages": 240},
]
for book in books:
    print(f"{book['title']} has {book['pages']} pages")
```

Notice the single quotes inside the f-string: `book['title']`. Before
Python 3.12, you couldn't reuse the f-string's own `"` inside the `{}`.

## Worked example: a gradebook

**The problem:** a teacher has some test scores for each student, and wants
each student's average. New scores keep arriving, sometimes for new students.

**Thinking it through:** we look things up by student name, so the gradebook is
a dictionary with names as keys. Each student has **several** scores that will
grow, so each value is a **list**.

```python
grades = {
    "Ana": [82, 90, 77],
    "Ben": [65, 70],
    "Cy": [95],
}

for name, scores in grades.items():
    average = sum(scores) / len(scores)
    print(f"{name}: {average:.1f}")
```

```
Ana: 83.0
Ben: 67.5
Cy: 95.0
```

Now a new score arrives. If the student is already in the gradebook, we add to
their list. If not, we give them a new list with just this score in it:

```python
name = "Dee"
score = 88

if name in grades:
    grades[name].append(score)
else:
    grades[name] = [score]

print(grades["Dee"])    # [88]
print(len(grades))      # 4
```

This *"add to it if it's there, create it if it isn't"* pattern is the same
idea as the counting pattern above, and you'll use it a lot.

## Common mistakes

**Looking up a key that isn't there.** You get a `KeyError`. Check with `in`
first, or use `.get()`.

**Forgetting that keys are case-sensitive.** `"ana"` and `"Ana"` are different
keys:

```python
ages = {"Ana": 12}
print("ana" in ages)    # False
print("Ana" in ages)    # True
```

When keys come from what the user types, clean them up (for example with
`.strip().title()`) before you use them.

**Expecting values from a plain loop.** `for x in ages:` gives you the
**keys**. Use `.values()` for the values, or `.items()` for both.

**Adding or removing keys while looping.** Python won't let a dictionary change
size while you're looping over it:

```python
ages = {"Ana": 12, "Ben": 14, "Cy": 11}
for name in ages:
    if ages[name] < 12:
        del ages[name]
```

```
RuntimeError: dictionary changed size during iteration
```

Loop over a **copy of the keys** instead. `list(ages)` gives you a list of the
keys, so the loop isn't affected when the dictionary changes:

```python
ages = {"Ana": 12, "Ben": 14, "Cy": 11}
for name in list(ages):
    if ages[name] < 12:
        del ages[name]
print(ages)    # {'Ana': 12, 'Ben': 14}
```

**Using a list as a key.** Keys can't be things that change, like lists. Use a
tuple instead:

```python
seats = {}
seats[(3, 4)] = "Ana"     # fine: row 3, seat 4
seats[[3, 5]] = "Ben"
```

```
TypeError: unhashable type: 'list'
```

("Unhashable" is Python's way of saying "this can change, so it can't be a
key". The exact wording can vary slightly between Python versions.)

## Check your understanding

Work out the answer before you open it.

**1.** What does this print?

```python
stock = {"apples": 3}
stock["apples"] += 2
stock["pears"] = 1
print(stock)
```

<details>
<summary>Answer</summary>

```
{'apples': 5, 'pears': 1}
```

`+=` works on a value just like on a variable. `"pears"` wasn't there, so
assigning to it adds it.

</details>

**2.** What does this print?

```python
data = {"a": 1, "a": 2}
print(len(data))
print(data["a"])
```

<details>
<summary>Answer</summary>

```
1
2
```

Keys are unique, so the second `"a"` replaces the first.

</details>

**3.** What does this print?

```python
colours = {"sky": "blue", "grass": "green"}
for thing in colours:
    print(thing)
```

<details>
<summary>Answer</summary>

```
sky
grass
```

Looping over a dictionary gives you the keys, in the order they were added.

</details>

**4.** What does this print?

```python
prices = {"tea": 2, "cake": 3}
print(prices.get("coffee", "not on the menu"))
print(sum(prices.values()))
```

<details>
<summary>Answer</summary>

```
not on the menu
5
```

</details>

## Summary

- A dictionary stores **key: value** pairs: `{"Ana": 12, "Ben": 14}`.
- Look up a value with `d[key]`. A missing key is a `KeyError`, so check with
  `key in d` or use `d.get(key, default)`.
- `d[key] = value` adds or changes a pair; `del d[key]` removes one.
- Keys are unique and case-sensitive. Values can be anything, even lists.
- A plain `for` loop gives you the keys. `.values()` gives the values, and
  `.items()` gives `(key, value)` tuples to unpack.
- Count things with `counts[x] = counts.get(x, 0) + 1`.
- Don't add or remove keys while looping over a dictionary: loop over
  `list(d)` instead.
- Keys must be things that can't change, like strings, numbers or tuples.

## Practice

### ✏️ Mini practices

Open `exercises.py` and replace each `None` with your answer. One practice
asks you to change a dictionary instead: write your code under the comment.

### 🏋️ Larger practice: Word counter

Open `practice.py` and write a program that counts the words in a piece of
text.

**Requirements**

- [ ] Ask for some text with `input()`.
- [ ] Make it lower case and split it into words.
- [ ] Remove the punctuation `.`, `,`, `!` and `?` from the start and end of
  each word. If that leaves an empty string (for example, a lone `!`), skip it.
- [ ] Count how many times each word appears, using a **dictionary**.
- [ ] Print `Total words:` followed by how many words there are altogether.
- [ ] Print `Unique words:` followed by how many **different** words there are.
- [ ] Print each word and its count on its own line, like `the: 3`, in the order
  the words **first appear** in the text.
- [ ] Print `Most common:` followed by the word that appears most often and its
  count, like `Most common: the (3 times)`. If there's a tie, pick the word that
  appears first in the text.

**Example run** (the user typed `The cat saw the dog. The dog ran!`)

```
Enter some text: The cat saw the dog. The dog ran!
Total words: 8
Unique words: 5
the: 3
cat: 1
saw: 1
dog: 2
ran: 1
Most common: the (3 times)
```

> **Hint:** you met `.strip()` in Unit 1 for removing spaces. Give it some
> characters and it removes those instead: `"dog.".strip(".,!?")` gives `"dog"`.

### ✅ Check your work

```bash
python check.py
```

This checks your mini practices **and** your larger practice. Keep going until
everything says `PASS`. Stuck? Answers are in the `solutions/` folder — but
try first!
