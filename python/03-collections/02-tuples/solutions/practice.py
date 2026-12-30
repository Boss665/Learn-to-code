"""Larger practice solution: Race results."""

how_many = int(input("How many runners? "))

results = []
for number in range(1, how_many + 1):
    name = input(f"Runner {number} name: ").strip()
    time = int(input(f"Runner {number} time: "))
    results.append((time, name))

results.sort()

print("Results:")
for place, result in enumerate(results, start=1):
    time, name = result
    print(f"{place}. {name} ({time}s)")

best_time, best_name = results[0]
worst_time, worst_name = results[-1]

print(f"Winner: {best_name}")
print(f"Gap: {worst_time - best_time}s")
