"""Unit 2, Lesson 02 mini practice solutions. Try them yourself first!"""

age = 15
has_ticket = True
is_raining = True
temperature = 12
day = "Tuesday"

can_see_film = has_ticket and age >= 18
is_teen = 13 <= age <= 19
is_weekend = day == "Saturday" or day == "Sunday"
needs_coat = is_raining or temperature < 15
picnic_weather = not is_raining and temperature >= 20

year_a = 1900
year_b = 2000
year_c = 2024
leap_a = (year_a % 4 == 0 and year_a % 100 != 0) or year_a % 400 == 0
leap_b = (year_b % 4 == 0 and year_b % 100 != 0) or year_b % 400 == 0
leap_c = (year_c % 4 == 0 and year_c % 100 != 0) or year_c % 400 == 0

if day == "Saturday" or day == "Sunday":
    plan = "Sleep in!"
else:
    plan = "Back to work."

name = ""
if name:
    greeting = f"Hello, {name}!"
else:
    greeting = "Hello, stranger!"
