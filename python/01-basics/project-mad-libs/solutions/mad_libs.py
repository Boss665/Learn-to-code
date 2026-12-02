"""Unit 1 Project sample solution: Mad Libs Story Generator."""

# Step 1: Ask for the six words (and clean them up!)
name = input("Name: ").strip().title()
adjective = input("Adjective: ").strip().lower()
noun = input("Noun: ").strip().lower()
verb = input("Verb ending in -ing: ").strip().lower()
place = input("Place: ").strip().lower()
number = int(input("Number: ").strip())

# Step 2: Print the title with a border
title = f"The Adventures of {name}".upper()
print("=" * 30)
print(f"{title:^30}")
print("=" * 30)

# Step 3: Build the story in a variable, then print it
story = (
    f"One day, {name} found a {adjective} {noun}.\n"
    f"It started {verb} all the way to {place}.\n"
    f"{name} followed it for {number} hours, then {number * 2} more just to be sure."
)
print(story)

# Step 4: Print the story's length
print(f"Story length: {len(story)} characters")
