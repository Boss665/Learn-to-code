"""Unit 2, Lesson 03 mini practice solutions. Try them yourself first!"""

# 1
total = 0
number = 1
while number <= 100:
    total += number
    number += 1

# 2
countdown = ""
n = 5
while n > 0:
    countdown += f"{n} "
    n -= 1
countdown += "Liftoff!"

# 3
power = 1
doublings = 0
while power < 1000:
    power *= 2
    doublings += 1

# 4
savings = 0
weeks = 0
while savings < 100:
    savings += 15
    weeks += 1

# 5
big_number = 98765
digit_count = 0
remaining = big_number
while remaining > 0:
    remaining //= 10
    digit_count += 1

# 6
first_multiple = 51
while True:
    if first_multiple % 7 == 0:
        break
    first_multiple += 1

# 7
total_without_threes = 0
number = 0
while number < 20:
    number += 1
    if number % 3 == 0:
        continue
    total_without_threes += number
