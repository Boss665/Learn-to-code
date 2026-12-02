"""Larger practice solution: Grade calculator."""

score = int(input("Score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Grade: {grade}")

if score >= 60:
    print("You passed.")
else:
    print("You did not pass.")

if score == 100:
    print("Perfect score!")
