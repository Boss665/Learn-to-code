"""Unit 2, Lesson 04 mini practice solutions. Try them yourself first!"""

# 1
total = 0
for number in range(1, 11):
    total += number

# 2
even_total = 0
for number in range(2, 21, 2):
    even_total += number

# 3 (starting at 0 would make everything 0, because 0 * anything is 0)
factorial = 1
for number in range(1, 7):
    factorial *= number

# 4
phrase = "programming is fun"
vowel_count = 0
for letter in phrase:
    if letter in "aeiou":
        vowel_count += 1

# 5
word = "stressed"
reversed_word = ""
for letter in word:
    reversed_word = letter + reversed_word

# 6
count_3_or_5 = 0
for number in range(1, 101):
    if number % 3 == 0 or number % 5 == 0:
        count_3_or_5 += 1

# 7
year = "2026"
digit_sum = 0
for digit in year:
    digit_sum += int(digit)

# 8
title = "Hello World From Python"
capitals = 0
for letter in title:
    if letter.isupper():
        capitals += 1
