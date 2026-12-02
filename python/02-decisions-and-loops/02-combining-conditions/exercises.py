"""Unit 2, Lesson 02 mini practices.

Replace each `None` with your answer. Run `python check.py` to check.
Use the variables below with `and`, `or` and `not` — don't just type
True or False!
"""

age = 15
has_ticket = True
is_raining = True
temperature = 12
day = "Tuesday"

# 1. True if the person has a ticket AND is at least 18 years old.
can_see_film = None

# 2. True if age is between 13 and 19, including 13 and 19.
#    (Try a chained comparison.)
is_teen = None

# 3. True if day is "Saturday" OR day is "Sunday".
is_weekend = None

# 4. True if it is raining OR the temperature is below 15.
needs_coat = None

# 5. True if it is NOT raining AND the temperature is at least 20.
picnic_weather = None

# 6. A year is a leap year if it can be divided by 4 but NOT by 100,
#    or if it can be divided by 400.
#    (Hint: "x can be divided by 4" is  x % 4 == 0.)
#    Work it out for each year below, using the year variables.
year_a = 1900
year_b = 2000
year_c = 2024
leap_a = None
leap_b = None
leap_c = None

# 7. Fix the bug! It's Tuesday, so plan should be "Back to work.",
#    but this code always says "Sleep in!".
if day == "Saturday" or "Sunday":
    plan = "Sleep in!"
else:
    plan = "Back to work."

# 8. name is empty. Use truthiness (if name:) to set greeting to
#    f"Hello, {name}!" when name has something in it, or to
#    "Hello, stranger!" when it's empty.
name = ""
greeting = None
