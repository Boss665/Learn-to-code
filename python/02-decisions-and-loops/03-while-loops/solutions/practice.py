"""Larger practice solution: Shopping total."""

items = 0
total = 0

while True:
    answer = input("Price (or done): ").strip()
    if answer.lower() == "done":
        break

    price = float(answer)
    if price < 0:
        print("Prices can't be negative.")
        continue

    items += 1
    total += price

print(f"Items: {items}")
print(f"Total: ${total:.2f}")

if total >= 50:
    print("You get free delivery!")
