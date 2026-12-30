# Unit 2 Project: Number Guessing Game

Time to put the whole unit together! You'll build a classic game: the computer
picks a secret number from 1 to 100, and the player keeps guessing until they
find it, with a hint after every guess.

**You'll use:** `while` loops, `if` / `elif` / `else`, `and` / `or`,
counting, `input()` and f-strings.

## Picking a random number

The starter file `guessing_game.py` already has these two lines at the top:

```python
import random

secret = random.randint(1, 100)
```

`random.randint(1, 100)` gives a random whole number from 1 to 100 (including
both 1 and 100), so the game is different every time. `import random` loads
Python's `random` module, a toolbox of ready-made code. You'll learn all
about `import` in Unit 6; for now, just leave those lines as they are and use
the `secret` variable.

## Requirements

Write your program in `guessing_game.py`.

- [ ] At the start, print a welcome message that tells the player to guess a
  number from 1 to 100.
- [ ] Keep asking the player for a guess with `input()` until they guess the
  secret number. Each guess is a whole number.
- [ ] After each guess, print **exactly** one of these:
  - `Out of range! Pick a number from 1 to 100.` if the guess is less than 1
    or more than 100
  - `Too low!` if the guess is smaller than the secret number
  - `Too high!` if the guess is bigger than the secret number
- [ ] Count the guesses. A guess that is **out of range doesn't count**.
- [ ] When the player gets it right, print `You got it in N guesses!`, where
  `N` is the number of guesses, then stop asking. The game ends there.
- [ ] Straight after that, print a rating based on the number of guesses:

  | Guesses | Rating |
  |---------|--------|
  | 1 to 5 | `Amazing!` |
  | 6 to 10 | `Nice work!` |
  | 11 or more | `Keep practising!` |

> **Tip:** don't print `Too low!`, `Too high!` or `Out of range!` anywhere else
> (for example, in your welcome message), so the checker doesn't get confused.

## Example run

The secret number was 37:

```
I'm thinking of a number from 1 to 100. Can you guess it?
Your guess: 50
Too high!
Your guess: 0
Out of range! Pick a number from 1 to 100.
Your guess: 25
Too low!
Your guess: 37
You got it in 3 guesses!
Amazing!
```

## Testing your game

Because the number is random, it's hard to test the ending. While you work,
you can **temporarily** print the secret at the start:

```python
print(f"(Psst, the secret is {secret})")
```

Remember to delete that line when you're done!

## Check your work

```bash
python check.py
```

The checker plays your game by guessing 1, 2, 3, ... in order (and also 100,
99, 98, ... in order), so it can test your game whatever the secret number is.

When everything says `PASS`, you've finished Unit 2. 🎉

## Stretch goals (optional)

These aren't checked. Try them if you want an extra challenge:

- If the player gets it in one guess, print `You got it in 1 guess!` instead
  of `1 guesses`.
- Give the player a maximum of 7 guesses. If they run out, tell them what the
  number was.
- After a game, ask `Play again? (yes/no)` and start a new game with a new
  secret number if they say yes. (Hint: put the whole game inside another
  `while` loop.)
- Say `Very close!` if the guess is within 3 of the secret number.

Stuck? A sample answer is in `solutions/guessing_game.py` — but try first!
