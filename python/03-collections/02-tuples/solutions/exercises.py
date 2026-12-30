"""Unit 3, Lesson 02 mini practice solutions. Try them yourself first!"""

point = (3, 7)
y = point[1]

colours = ("red", "green", "blue", "green")
colour_count = len(colours)
green_count = colours.count("green")

person = ("Ada", 36, "London")
name, age, city = person

a = 1
b = 2
a, b = b, a

one_item = (5,)

numbers_list = [1, 2, 3]
numbers_tuple = tuple(numbers_list)

prices = [("apple", 2), ("bread", 3), ("milk", 4)]
total_price = 0
for item, price in prices:
    total_price += price

scores = [("Ana", 82), ("Ben", 95), ("Cy", 78)]
top_name = ""
top_score = 0
for person_name, score in scores:
    if score > top_score:
        top_score = score
        top_name = person_name
