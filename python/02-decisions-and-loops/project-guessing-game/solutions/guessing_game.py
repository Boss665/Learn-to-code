"""Unit 2 Project sample solution: Number Guessing Game."""

import random

secret = random.randint(1, 100)   # a random whole number from 1 to 100

# Step 1: Print a welcome message
print("I'm thinking of a number from 1 to 100. Can you guess it?")

# Step 2: Keep asking for guesses until the player finds the secret number.
#         Give a hint after each guess, and count the guesses.
guesses = 0

while True:
    guess = int(input("Your guess: "))

    if guess < 1 or guess > 100:
        print("Out of range! Pick a number from 1 to 100.")
        continue

    guesses += 1

    if guess < secret:
        print("Too low!")
    elif guess > secret:
        print("Too high!")
    else:
        break

# Step 3: Say how many guesses it took, and print a rating
print(f"You got it in {guesses} guesses!")

if guesses <= 5:
    print("Amazing!")
elif guesses <= 10:
    print("Nice work!")
else:
    print("Keep practising!")
