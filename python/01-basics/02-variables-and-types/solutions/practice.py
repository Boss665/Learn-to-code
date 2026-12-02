"""Larger practice solution: Tip calculator."""

bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percentage: "))
people = int(input("Number of people: "))

tip = bill * tip_percent / 100
total = bill + tip
each = total / people

print(f"Tip: {tip}")
print(f"Total: {total}")
print(f"Each person pays: {round(each, 2)}")
