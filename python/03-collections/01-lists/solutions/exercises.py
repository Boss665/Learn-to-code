"""Unit 3, Lesson 01 mini practice solutions. Try them yourself first!"""

fruits = ["apple", "banana", "cherry", "date", "elderberry"]
first_fruit = fruits[0]
last_fruit = fruits[-1]
fruit_count = len(fruits)
middle = fruits[1:4]
has_cherry = "cherry" in fruits

numbers = [8, 3, 12, 5, 1]
biggest = max(numbers)
numbers_total = sum(numbers)
numbers_sorted = sorted(numbers)

shopping = ["milk", "eggs"]
shopping.append("bread")
shopping.remove("milk")
shopping[0] = "free-range eggs"

squares = []
for number in range(1, 6):
    squares.append(number * number)

sentence = "the quick brown fox"
words = sentence.split()
joined = "-".join(words)
