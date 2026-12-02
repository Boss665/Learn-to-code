"""Unit 3, Lesson 03 mini practice solutions. Try them yourself first!"""

ages = {"Ana": 12, "Ben": 14, "Cy": 11}
ben_age = ages["Ben"]
dee_age = ages.get("Dee", 0)
people_count = len(ages)
has_cy = "Cy" in ages
total_age = sum(ages.values())

oldest = ""
oldest_age = 0
for name, age in ages.items():
    if age > oldest_age:
        oldest = name
        oldest_age = age

capitals = {"France": "Paris", "Japan": "Kyoto"}
capitals["Kenya"] = "Nairobi"
capitals["Japan"] = "Tokyo"
del capitals["France"]

word = "banana"
letter_counts = {}
for letter in word:
    letter_counts[letter] = letter_counts.get(letter, 0) + 1

stock = {"apples": 0, "pears": 4, "plums": 0, "figs": 7}
sold_out = []
for item, amount in stock.items():
    if amount == 0:
        sold_out.append(item)
