"""Unit 2, Lesson 01 mini practice solutions. Try them yourself first!"""

temperature = 31
if temperature > 25:
    weather = "hot"
else:
    weather = "not hot"

number = 7
if number % 2 == 0:
    parity = "even"
else:
    parity = "odd"

score = 74
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

password = "open sesame"
if password == "open sesame":
    message = "Welcome!"
else:
    message = "Access denied."

answer = "  YES "
if answer.strip().lower() == "yes":
    said_yes = True
else:
    said_yes = False
# Shorter: said_yes = answer.strip().lower() == "yes"

balance = 20
price = 35
if balance >= price:
    result = "Bought it!"
else:
    result = f"Need ${price - balance} more."

height = 120
if height > 100:
    size = "large"
elif height > 50:
    size = "medium"
else:
    size = "small"

word = "apple"
if word[0] in "aeiou":
    article = "an"
else:
    article = "a"
phrase = f"{article} {word}"
