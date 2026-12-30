"""Larger practice solution: Cinema tickets."""

age = int(input("Age: "))
student_answer = input("Student card? (yes/no): ").strip().lower()
day = input("Day: ").strip().lower()

has_student_card = student_answer == "yes" or student_answer == "y"

if age < 3:
    price = 0
elif age <= 12:
    price = 6
elif age >= 65:
    price = 7
elif has_student_card:
    price = 8
else:
    price = 12

if day == "tuesday" and price > 0:
    price = price - 2

print(f"Ticket price: ${price}")
