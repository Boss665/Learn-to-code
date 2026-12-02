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
(the value).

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
