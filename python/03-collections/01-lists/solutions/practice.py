"""Larger practice solution: Class scores."""

how_many = int(input("How many scores? "))

scores = []
for number in range(1, how_many + 1):
    scores.append(int(input(f"Score {number}: ")))

average = sum(scores) / len(scores)

above = 0
for score in scores:
    if score > average:
        above += 1

print(f"Highest: {max(scores)}")
print(f"Lowest: {min(scores)}")
print(f"Average: {average:.2f}")
print(f"Above average: {above}")
print(f"Sorted: {sorted(scores)}")
