# Unit 1 Project: Mad Libs Story Generator

Time to put the whole unit together! You'll build a word game: the program asks
the player for some words, then drops them into a silly story.

**You'll use:** `print`, `input()`, variables, type conversion, maths,
string methods, f-strings and format specs.

## Requirements

Write your program in `mad_libs.py`.

- [ ] Ask the player for six words, **in this order**, using `input()`:
  1. a name
  2. an adjective (a describing word, like *sparkly*)
  3. a noun (a thing, like *teapot*)
  4. a verb ending in "ing" (like *dancing*)
  5. a place
  6. a whole number
- [ ] Clean every answer: remove spaces from both ends.
- [ ] Use the name in **Title Case** in the story, and make the other five
  words **lower case**, however the player typed them.
- [ ] Before the story, print a title that includes the name in **UPPER CASE**,
  with a border line of `=` signs above and below it.
- [ ] Print a story of **at least three sentences** that uses all six words.
- [ ] Use the number in a calculation: somewhere in the story, include the
  number **doubled**.
- [ ] After the story, print `Story length: N characters`, where `N` is the
  length of your story (use `len()`).

> **Tip:** build the story in a variable first, then print it. That makes the
> last requirement easy. You can make one long string with `\n` for new lines,
> or join several smaller strings together with `+`.

## Example run

The player typed `  alex `, `SPARKLY`, `Teapot`, `dancing`, `the moon` and `7`:

```
Name:   alex
Adjective: SPARKLY
Noun: Teapot
Verb ending in -ing: dancing
Place: the moon
Number: 7
==============================
    THE ADVENTURES OF ALEX
==============================
One day, Alex found a sparkly teapot.
It started dancing all the way to the moon.
Alex followed it for 7 hours, then 14 more just to be sure.
Story length: 141 characters
```

Your story can say anything you like, as long as it meets the requirements!

## Check your work

```bash
python check.py
```

When everything says `PASS`, you've finished Unit 1. 🎉

## Stretch goals (optional)

These aren't checked. Try them if you want an extra challenge:

- Make the `=` border exactly as wide as the title. (Hint: `len()` and `*`.)
- Ask for more words and write a longer story.
- Count how many times the letter "a" appears in the story and print it.
- Print the story's title centred inside a box of `*` characters.

Stuck? A sample answer is in `solutions/mad_libs.py` — but try first!
