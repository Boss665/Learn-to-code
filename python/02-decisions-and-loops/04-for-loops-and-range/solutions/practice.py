"""Larger practice solution: Password checker."""

password = input("Password: ")

uppercase = 0
lowercase = 0
digits = 0
symbols = 0

for character in password:
    if character.isupper():
        uppercase += 1
    elif character.islower():
        lowercase += 1
    elif character.isdigit():
        digits += 1
    else:
        symbols += 1

print(f"Length: {len(password)}")
print(f"Uppercase letters: {uppercase}")
print(f"Lowercase letters: {lowercase}")
print(f"Digits: {digits}")
print(f"Symbols: {symbols}")

score = 0
if len(password) >= 8:
    score += 1
if uppercase > 0:
    score += 1
if lowercase > 0:
    score += 1
if digits > 0:
    score += 1
if symbols > 0:
    score += 1

print(f"Score: {score}/5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Medium")
else:
    print("Strength: Weak")
